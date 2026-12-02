from django.contrib.auth import get_user_model
from rest_framework import serializers
from .models import TenantMembership

User = get_user_model()


class TenantMembershipSerializer(serializers.ModelSerializer):
    tenant_slug = serializers.CharField(source="tenant.slug", read_only=True)
    tenant_name = serializers.CharField(source="tenant.name", read_only=True)
    tenant_type = serializers.CharField(source="tenant.tenant_type", read_only=True)

    class Meta:
        model = TenantMembership
        fields = [
            "id",
            "tenant",
            "tenant_slug",
            "tenant_name",
            "tenant_type",
            "role",
            "is_active",
            "created_at",
        ]
        read_only_fields = ["id", "created_at"]


class UserProfileSerializer(serializers.ModelSerializer):
    memberships = TenantMembershipSerializer(many=True, read_only=True)

    class Meta:
        model = User
        fields = [
            "id",
            "email",
            "full_name",
            "phone",
            "is_active",
            "created_at",
            "memberships",
        ]
        read_only_fields = ["id", "email", "is_active", "created_at", "memberships"]


class RegisterSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True, min_length=8)

    class Meta:
        model = User
        fields = ["id", "email", "full_name", "phone", "password"]
        read_only_fields = ["id"]

    def create(self, validated_data):
        return User.objects.create_user(
            email=validated_data["email"],
            password=validated_data["password"],
            full_name=validated_data["full_name"],
            phone=validated_data.get("phone", ""),
        )