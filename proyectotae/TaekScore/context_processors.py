def profile_context(request):
    if request.user.is_authenticated:
        return {
            "user_profile": request.user
        }

    return {
        "user_profile": None
    }