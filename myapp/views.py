from rest_framework import viewsets
from rest_framework.decorators import action
from rest_framework.response import Response

from .models import Field, Ranking, University
from .serializers import FieldSerializer, RankingSerializer, UniversityFullSerializer


class UniversityViewSet(viewsets.ModelViewSet):
    serializer_class = UniversityFullSerializer
    lookup_field = "slug"

    def get_queryset(self):
        queryset = University.objects.prefetch_related("rankings__field")
        params = self.request.query_params

        country = params.get("country")
        if country:
            queryset = queryset.filter(country__iexact=country)

        grant = params.get("grant")
        if grant in ("true", "false"):
            queryset = queryset.filter(international_grant=(grant == "true"))

        search = params.get("search")
        if search:
            queryset = queryset.filter(name__icontains=search)

        return queryset

    @action(detail=False, methods=["get"])
    def countries(self, request):
        values = (
            University.objects.values_list("country", flat=True)
            .distinct()
            .order_by("country")
        )
        return Response(list(values))


class FieldViewSet(viewsets.ModelViewSet):
    queryset = Field.objects.all()
    serializer_class = FieldSerializer
    lookup_field = "slug"


class RankingViewSet(viewsets.ModelViewSet):
    serializer_class = RankingSerializer

    def get_queryset(self):
        queryset = Ranking.objects.select_related("field", "university")
        field = self.request.query_params.get("field")
        if field:
            queryset = queryset.filter(field__slug=field)
        return queryset