from typing import TypeVar

from apps.core.models import BaseModel
from rest_framework import serializers

T = TypeVar("T", bound=BaseModel)


class BaseSerializer(serializers.ModelSerializer[T]):
    class Meta:
        abstract = True
        fields = ["uuid", "created", "modified"]
        read_only_fields = ["uuid", "created", "modified"]
