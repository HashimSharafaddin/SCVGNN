from django import template
from django.contrib.auth.decorators import login_required
from django.http import HttpResponse, HttpResponseRedirect, JsonResponse
from django.template import loader
from django.template.loader import render_to_string
from django.urls import reverse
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


@login_required(login_url="/login/")
def home(request):
    context = {
        'segment': 'index',
        'app_name': static_texts.proj_name,
        'app_desc': static_texts.proj_desc,
        'about_us': static_texts.about_us,
        'developers': devs_data.developers,
        'article_list': articles_data.articles,
        'intro_1': intro_data.intro_one,
        'intro_2': intro_data.intro_two,
        'intro_3': intro_data.intro_three,
        'intro_4': intro_data.intro_four,
    }

    html_template = loader.get_template('home/home.html')
    return HttpResponse(html_template.render(context, request))


@login_required(login_url="/login/")
def pages(request):
    context = {}
    try:

        load_template = request.path.split('/')[-1]
        print(load_template)

        if load_template == 'admin':
            return HttpResponseRedirect(reverse('admin:index'))
        context['segment'] = load_template
        #
        if load_template == 'scan.html':
            return redirect('/scan')
        context['segment'] = load_template

        if load_template == 'history.html':
            return redirect('/history')
        context['segment'] = load_template


        # html_template = loader.get_template('home/' + load_template)
        # return HttpResponse(html_template.render(context, request))

    except template.TemplateDoesNotExist:

        html_template = loader.get_template('home/page-404.html')
        return HttpResponse(html_template.render(context, request))

    except:
        html_template = loader.get_template('home/page-500.html')
        return HttpResponse(html_template.render(context, request))


@never_cache
@login_required(login_url="/login/")
def scan_page(request):
    context = {'segment': 'scan'}
    scan_result = None

    if request.method == 'POST':
        scan_result = handle_scan_logic(request, request.user.id)
        if isinstance(scan_result, ContractScanReport):
            return redirect(f'/scan_results/?result={scan_result.id}')
        else:
            form = ScanFileForm(request.POST, request.FILES)
            context.update({
                'form': form,
                'scan_result': scan_result
            })
    else:
        form = ScanFileForm()  # Create an instance of the form
        context.update({
            'form': form,
            'scan_result': None
        })

    print(scan_result)
    return render(request, 'home/scan.html', context)


def handle_scan_logic(request, u_id):
    scan_result = None
    form = ScanFileForm(request.POST, request.FILES)

    if form.is_valid():
        contract_name = form.cleaned_data['contract_name']

        # File upload
        if form.cleaned_data['contract_file']:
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
            if res is None:
                scan_result = msg
            else:
                scan_result = res

        # Text input
        elif form.cleaned_data['contract_input']:
            contract_code = form.cleaned_data['contract_input']
            res, msg = scan_file(contract_name, 1, '', contract_code, u_id)
            scan_result = msg if res is None else res

        else:
            scan_result = 'No contract content provided'

        # Clear form after success
    else:
        scan_result = 'Form is invalid'

    #     {
    #     'form': form,
    #     'scan_result': scan_result
    # }

    return scan_result


@login_required(login_url="/login/")
def show_scan_results(request):
    res_param = request.GET.get('result')  # Get the result from the query parameter
    if res_param is None:
        return redirect('scan_page')

    scan_result = ContractScanReport.objects.get(id=res_param)  # Get all invoices
    return render(request, 'home/scan_result.html', {'scan_result': scan_result})


def history_page(request):
    history_list = ContractScanReport.objects.all()  # Get all invoices
    context = {'segment': 'history', 'history_list': history_list}

    return render(request, 'home/history.html', context)


def search_history(request):
    query = request.GET.get('q', '')
    history_list = ContractScanReport.objects.filter(contract_name__icontains=query)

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
