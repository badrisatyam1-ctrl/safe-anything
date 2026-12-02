def django_login(request):
    return HttpResponseRedirect(request.GET.get("next"))

def django_move(request):
    return HttpResponsePermanentRedirect(request.GET["to"])

async def fastapi_style(request):
    return RedirectResponse(request.query_params["next"])

async def fastapi_keyword(request):
    return RedirectResponse(url=request.query_params["next"])

def fixed_django(request):
    return HttpResponseRedirect("/home")

def fixed_fastapi(request):
    return RedirectResponse(url="/")

def same_page(request):
    return HttpResponseRedirect(request.path)

async def named_route(request):
    return RedirectResponse(request.url_for("home"))
