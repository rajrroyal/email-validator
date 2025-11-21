from rest_framework import serializers


class EmailValidationSerializer(serializers.Serializer):
    email = serializers.EmailField()
    ip_address = serializers.IPAddressField()
    async_mode = serializers.BooleanField(default=False)


