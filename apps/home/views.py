from django.contrib.auth.decorators import login_required
from django.http import HttpResponse, HttpResponseRedirect, JsonResponse
from django.template import loader
from django.template.loader import render_to_string
from django.views.decorators.cache import never_cache
from django.views.decorators.csrf import csrf_exempt

from apps.home.forms import ScanFileForm
from contracts.models import ContractScanReport
from contracts.processing import scan_file
from utils.texts import static_texts, articles_data, devs_data, intro_data
import os
from django.shortcuts import render, redirect
from django.conf import settings


def index(request):

    uid = request.user.id
    if uid :
        return redirect('/scan')


    context = {
        'segment': 'index',
        'app_name': static_texts.proj_name,
        'app_desc': static_texts.proj_desc,
        'about_us': static_texts.about_us,
        'article_list': articles_data.articles,
        'developers': devs_data.developers,
        'intro_1': intro_data.intro_one,
        'intro_2': intro_data.intro_two,
        'intro_3': intro_data.intro_three,
        'intro_4': intro_data.intro_four,
    }

    html_template = loader.get_template('home/index.html')
    return HttpResponse(html_template.render(context, request))


def error_404(request, exception=None):
    return render(request, "home/page-404.html", status=404)


def error_500(request):
    return render(request, "home/page-500.html", status=500)


@never_cache
@login_required(login_url="/login/")
def scan_page(request):
    context = {'segment': 'scan'}
    scan_result = None

    if request.method == 'POST':
        # Important: keep the bound form so uploads + validation errors work correctly.
        form = ScanFileForm(request.POST, request.FILES)

        if form.is_valid():
            scan_result = handle_scan_logic_from_form(form, request.user.id)
            if isinstance(scan_result, ContractScanReport):
                return redirect(f'/scan_results/?result={scan_result.id}')
        else:
            # Let the template show per-field + non-field errors.
            scan_result = None

        context.update({'form': form, 'scan_result': scan_result})
    else:
        form = ScanFileForm()
        context.update({'form': form, 'scan_result': None})

    print(scan_result)
    return render(request, 'home/scan.html', context)


def handle_scan_logic_from_form(form: ScanFileForm, u_id):
    contract_name = form.cleaned_data['contract_name']

    # File upload
    if form.cleaned_data.get('contract_file'):
        solidity_file = form.cleaned_data['contract_file']
        filename_base = solidity_file.name.replace('.sol', '')
        filename = f"{filename_base}_{contract_name}.sol"
        output_path = os.path.join(settings.MEDIA_ROOT, filename)
        os.makedirs(os.path.dirname(output_path), exist_ok=True)
        with open(output_path, 'wb') as f:
            for chunk in solidity_file.chunks():
                f.write(chunk)

        # Scan uploaded file
        res, msg = scan_file(contract_name, 2, output_path, None, u_id)
        return msg if res is None else res

    # Text input
    if form.cleaned_data.get('contract_input'):
        contract_code = form.cleaned_data['contract_input']
        res, msg = scan_file(contract_name, 1, '', contract_code, u_id)
        return msg if res is None else res

    # Should not happen because form.clean() enforces exactly one input.
    return 'No contract content provided'


@login_required(login_url="/login/")
def show_scan_results(request):
    res_param = request.GET.get('result')  # Get the result from the query parameter
    if res_param is None or res_param == '':
        return redirect('/scan')

    scan_result = ContractScanReport.objects.get(id=res_param)  # Get all invoices
    return render(request, 'home/scan_result.html', {'scan_result': scan_result, 'segment': 'scan'})


@login_required(login_url="/login/")
def history_page(request):
    history_list = ContractScanReport.objects.all().order_by('-id')  # Get all invoices
    context = {'segment': 'history', 'history_list': history_list}

    return render(request, 'home/history.html', context)


@login_required(login_url="/login/")
def search_history(request):
    query = request.GET.get('q', '')
    history_list = ContractScanReport.objects.filter(contract_name__icontains=query).order_by('-id')

    html = render_to_string('home/history_table_rows.html', {'history_list': history_list})
    return JsonResponse({'html': html})


@csrf_exempt
@login_required
def delete_history_item(request, item_id):
    if request.method == 'POST':
        try:
            item = ContractScanReport.objects.get(pk=item_id)
            item.delete()
            return JsonResponse({'success': True})
        except ContractScanReport.DoesNotExist:
            return JsonResponse({'error': 'Item not found'}, status=404)
    return JsonResponse({'error': 'Invalid request'}, status=400)
