from django.urls import re_path

from swiftbrowser import views

urlpatterns = [
    re_path(r"^login/$", views.login, name="login"),
    re_path(r"^$", views.containerview, name="containerview"),
    re_path(
        r"^public/(?P<account>.+?)/(?P<container>.+?)/(?P<prefix>(.+)+)?$",
        views.public_objectview,
        name="public_objectview",
    ),
    re_path(
        r"^toggle_public/(?P<container>.+?)/$",
        views.toggle_public,
        name="toggle_public",
    ),
    re_path(
        r"^tempurl/(?P<container>.+?)/(?P<objectname>.+?)$",
        views.tempurl,
        name="tempurl",
    ),
    re_path(
        r"^upload/(?P<container>.+?)/(?P<prefix>.+)?$",
        views.upload,
        name="upload",
    ),
    re_path(
        r"^create_pseudofolder/(?P<container>.+?)/(?P<prefix>.+)?$",
        views.create_pseudofolder,
        name="create_pseudofolder",
    ),
    re_path(r"^create_container$", views.create_container, name="create_container"),
    re_path(
        r"^delete_container/(?P<container>.+?)$",
        views.delete_container,
        name="delete_container",
    ),
    re_path(
        r"^download/(?P<container>.+?)/(?P<objectname>.+?)$",
        views.download,
        name="download",
    ),
    re_path(
        r"^delete/(?P<container>.+?)/(?P<objectname>.+?)$",
        views.delete_object,
        name="delete_object",
    ),
    re_path(
        r"^objects/(?P<container>.+?)/(?P<prefix>(.+)+)?$",
        views.objectview,
        name="objectview",
    ),
    re_path(r"^acls/(?P<container>.+?)/$", views.edit_acl, name="edit_acl"),
]
