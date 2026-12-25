from rest_framework import serializers

from .models import Field, Ranking, University


class UniversitySerializer(serializers.ModelSerializer):
    class Meta:
        model = University
        fields = "__all__"


class FieldSerializer(serializers.ModelSerializer):
    class Meta:
        model = Field
        fields = "__all__"


class RankingSerializer(serializers.ModelSerializer):
    class Meta:
        model = Ranking
        fields = ["id", "field", "university", "rank"]

    def to_representation(self, instance):
        data = super().to_representation(instance)
        data["field"] = FieldSerializer(instance.field).data
        data["university"] = UniversitySerializer(
            instance.university, context=self.context
        ).data
        return data


class RankingInlineSerializer(serializers.Serializer):
    field_name = serializers.CharField()
    field_slug = serializers.SlugField(required=False)
    rank = serializers.IntegerField(min_value=1)


class UniversityFullSerializer(serializers.ModelSerializer):
    rankings = RankingInlineSerializer(many=True, required=False, write_only=True)

    class Meta:
        model = University
        fields = [
            "id", "name", "slug", "country", "city", "ownership", "founded_year",
            "description", "image", "international_grant", "grant_details",
            "avg_sat", "avg_gpa", "ielts_requirement", "acceptance_rate",
            "annual_intake", "tuition", "programs", "rankings",
        ]

    def create(self, validated_data):
        rankings_data = validated_data.pop("rankings", [])
        university = University.objects.create(**validated_data)
        self._save_rankings(university, rankings_data)
        return university

    def update(self, instance, validated_data):
        rankings_data = validated_data.pop("rankings", None)
        for attr, value in validated_data.items():
            setattr(instance, attr, value)
        instance.save()
        if rankings_data is not None:
            instance.rankings.all().delete()
            self._save_rankings(instance, rankings_data)
        return instance

    def _save_rankings(self, university, rankings_data):
        for item in rankings_data:
            slug = item.get("field_slug") or item["field_name"].lower().replace(" ", "-")
            field, _ = Field.objects.get_or_create(
                slug=slug,
                defaults={"name": item["field_name"]},
            )
            Ranking.objects.update_or_create(
                field=field,
                university=university,
                defaults={"rank": item["rank"]},
            )

    def to_representation(self, instance):
        data = super().to_representation(instance)
        data["rankings"] = [
            {"field": r.field.name, "field_slug": r.field.slug, "rank": r.rank}
            for r in instance.rankings.select_related("field").all()
        ]
        return data
