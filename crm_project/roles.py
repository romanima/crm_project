import functools

from django.contrib.auth.decorators import login_required
from django.core.exceptions import PermissionDenied
from django.utils.decorators import method_decorator

GROUP_MARKETER = 'маркетолог'
GROUP_OPERATOR = 'оператор'
GROUP_MANAGER = 'менеджер'


def _check_user(request, group_names):
    if request.user.is_authenticated and (
        request.user.is_superuser
        or request.user.groups.filter(name__in=group_names).exists()
    ):
        return
    raise PermissionDenied


def role_required(*group_names):
    def decorator(view):
        if isinstance(view, type):
            original_dispatch = view.dispatch

            @functools.wraps(original_dispatch)
            def dispatch(self, request, *args, **kwargs):
                _check_user(request, group_names)
                return original_dispatch(self, request, *args, **kwargs)

            dispatch = method_decorator(login_required)(dispatch)
            view.dispatch = dispatch
            return view
        else:
            @functools.wraps(view)
            @login_required
            def wrapped(request, *args, **kwargs):
                _check_user(request, group_names)
                return view(request, *args, **kwargs)
            return wrapped
    return decorator


def marketer_required(view):
    return role_required(GROUP_MARKETER)(view)


def operator_required(view):
    return role_required(GROUP_OPERATOR)(view)


def manager_required(view):
    return role_required(GROUP_MANAGER)(view)
