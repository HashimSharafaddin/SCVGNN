from rest_framework import serializers
from contracts.models import ContractScanReport
from users.models import CustomUser
from utils.base_serializer import MyBaseSerializer


class SaveReportSerializer(serializers.ModelSerializer):
    userId = serializers.SerializerMethodField()

    class Meta:
        model = ContractScanReport
        fields = [
            'contract_name',
            'contract_file_name',
            'contract_content_text',
            'Vulnerability_found',
            'vulnerability_count',
            'status',
            'report',
            'reportDetections',
            'security_score',
            'threat_score',
            'contract_type',
            'userId',
            # 'reportDetections',

        ]

    def create(self, validated_data):
        validated_data.pop('id', None)
        validated_data['contract_name'] = self.initial_data.get('contract_name')
        validated_data['createdUser'] = CustomUser.objects.get(id=self.initial_data.get('userId'))
        validated_data['reportDetections'] = self.initial_data.get('reportDetections')

        return super().create(validated_data)

    def save(self, **kwargs):
        return self.create(self.validated_data)

    def validate(self, attrs):
        if self.initial_data.get('contract_name') is None:
            raise serializers.ValidationError({"reportDetections": "contract name is required."})
        # elif self.initial_data.get('contract_file_name') is None:
        #     raise serializers.ValidationError({"reportText": "contract_file_name is required."})
        return attrs


##############################################

class ScanHistoryListSerializer(MyBaseSerializer):
    date = serializers.SerializerMethodField()
    time = serializers.SerializerMethodField()

    class Meta:
        model = ContractScanReport
        fields = [
            'contract_name',
            'contract_file_name',
            'Vulnerability_found',
            'vulnerability_count',
            'status',
            'report',
            'security_score',
            'threat_score',
            'contract_type',
            'createdUser',
            'date',
            'time',
            # 'reportDetections',

        ]

    def get_date(self, obj):
        return obj.createDate.date()

    def get_time(self, obj):
        return obj.createDate.strftime('%H:%M')


##############################################

