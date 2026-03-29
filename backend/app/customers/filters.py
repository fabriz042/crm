import django_filters
from django.db.models import Q
from django.utils import timezone

from .models import Customer


class CustomerFilterSet(django_filters.FilterSet):
    birthday_this_week = django_filters.BooleanFilter(
        method='filter_birthday_this_week'
    )

    class Meta:
        model = Customer
        fields = []

    def filter_birthday_this_week(self, queryset, name, value):
        if not value:
            return queryset

        today = timezone.now().date()
        end = today + timezone.timedelta(days=7)

        if today.year == end.year:
            if today.month == end.month:
                return queryset.filter(
                    birth_date__month=today.month,
                    birth_date__day__range=(today.day, end.day),
                )
            else:
                return queryset.filter(
                    Q(
                        birth_date__month=today.month,
                        birth_date__day__gte=today.day,
                    )
                    |
                    Q(
                        birth_date__month=end.month,
                        birth_date__day__lte=end.day,
                    )
                )

        return queryset.filter(
            Q(
                birth_date__month=today.month,
                birth_date__day__gte=today.day,
            )
            |
            Q(
                birth_date__month=end.month,
                birth_date__day__lte=end.day,
            )
        )