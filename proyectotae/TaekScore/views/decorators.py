from functools import wraps
from django.shortcuts import redirect

def admin_required(view_func):

    @wraps(view_func)
    def _wrapped_view(request, *args, **kwargs):
        admin_id = request.session.get("admin_id")

        if admin_id is None:
    
            return redirect("login")

        return view_func(request, *args, **kwargs)

    return _wrapped_view