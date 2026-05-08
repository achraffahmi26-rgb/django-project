from django import template

register = template.Library()

@register.filter
def div(value, arg):
    """Division template filter"""
    try:
        return float(value) / float(arg)
    except (ValueError, ZeroDivisionError):
        return 0

@register.filter
def mul(value, arg):
    """Multiplication template filter"""
    try:
        return float(value) * float(arg)
    except (ValueError):
        return 0
