import os
from django.conf import settings
from django.db import models
from users.models import CustomUser


class ContractScanReport(models.Model):
    id = models.AutoField(primary_key=True)
    # reportDetections = models.JSONField(db_column='report_detections', blank=True, null=True)
    contract_name = models.TextField(blank=True, null=False)
    contract_file_name = models.TextField(blank=True, null=True)
    contract_content_text = models.TextField(blank=True, null=True)
    contract_type = models.IntegerField(blank=False, null=False, default=0)
    Vulnerability_found = models.TextField(blank=True, null=False)
    report = models.TextField(blank=True, null=False)
    vulnerability_count = models.IntegerField(blank=False, null=False, default=0)
    status = models.IntegerField(blank=False, null=False, default=0)
    security_score = models.IntegerField(blank=False, null=False, default=0)
    threat_score = models.IntegerField(blank=False, null=False, default=0)
    createDate = models.DateTimeField(auto_now_add=True, editable=False)
    createdUser = models.ForeignKey(CustomUser, on_delete=models.SET_NULL, to_field='id',
                                    blank=True, null=True, related_name='upload_report_user_set', )

    # def __str__(self):
    #     return f"{self.createdUser}_{self.id}"

    class Meta:
        db_table = 'contract_scan_result'

    def delete(self, *args, **kwargs):
        if self.contract_file_name:
            i_path = os.path.join(settings.MEDIA_ROOT, self.contract_file_name.lstrip('/'))
            if os.path.exists(i_path):
                try:
                    os.remove(i_path)
                except Exception as e:
                    print(f"Error deleting file {i_path}: {e}")
        super().delete(*args, **kwargs)
