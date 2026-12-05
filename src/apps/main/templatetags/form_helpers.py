from django import template

register = template.Library()


@register.filter
def to_select_options(bound_field):
    if not bound_field:
        return []
    return [
        {"value": str(value), "label": str(label)}
        for value, label in bound_field.field.choices
        if value != ""
    ]
