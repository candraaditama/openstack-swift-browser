# OpenStack Swift Browser

A web-based file browser for [OpenStack Swift](https://docs.openstack.org/swift/latest/) object storage, written as a Django application. It lets users sign in with their Swift credentials, browse containers and pseudo-folders, upload and download objects, generate temporary URLs, and manage container ACLs without using command-line tools.

![Screenshot](2.PNG)

## Features

- Login against Swift (temp auth or Keystone) and keep credentials in a signed session cookie
- Browse containers, pseudo-folders and objects with breadcrumb navigation
- Upload objects through Swift formpost (HMAC signed, no proxy through the web server)
- Download objects with auto-generated temporary URLs
- Create and delete containers, pseudo-folders and objects
- Sharing: public containers, temporary URLs and container ACL (read/write) management

## Technology stack

| Component | Version |
| --------- | ------- |
| Python | 3.13 (3.10+) |
| Django | 5.2 LTS (6.x ready) |
| Bootstrap | 5.3.9 (CDN) |
| Font Awesome | 6.7.2 (CDN) |
| python-swiftclient | latest |

JavaScript is limited to Bootstrap's bundled plugins plus a small vanilla script for the upload form, so jQuery is no longer required.

## Requirements

```
Python >= 3.10
Django >= 5.2
python-swiftclient >= 4.0
```

Install the dependencies:

```bash
python -m pip install "Django>=5.2" "python-swiftclient>=4.0"
```

## Installation

The repository contains the reusable Django app `swiftbrowser` (views, forms, URLconf, templates and template tags). Add it to an existing Django project:

1. Copy the folder into your project so that it is importable as `swiftbrowser`.
2. Add the app to your `INSTALLED_APPS`:

   ```python
   INSTALLED_APPS = [
       # ...
       "django.contrib.sessions",
       "django.contrib.messages",
       "django.contrib.staticfiles",
       "swiftbrowser",
   ]
   ```

3. Include the URLs in your project's URLconf:

   ```python
   from django.urls import include, path

   urlpatterns = [
       path("", include("swiftbrowser.urls")),
   ]
   ```

4. Copy `settings.py` values that you need (templates, middleware, Swift endpoints) into your project settings, or use `swiftbrowser.settings` as a reference.

5. Apply migrations for the built-in apps and start the development server:

   ```bash
   python manage.py migrate
   python manage.py runserver 127.0.0.1:8000
   ```

   Then open http://127.0.0.1:8000/.

## Configuration

All connection settings can be provided through environment variables, so nothing sensitive has to be committed:

| Variable | Default | Description |
| -------- | ------- | ----------- |
| `DJANGO_SECRET_KEY` | insecure development key | Secret key for session signing — **set this in production** |
| `DJANGO_DEBUG` | `0` | Set to `1` to enable debug mode |
| `DJANGO_ALLOWED_HOSTS` | `*` | Comma-separated list of allowed hostnames |
| `DJANGO_TIME_ZONE` | `Asia/Jakarta` | Time zone used in templates |
| `SWIFT_AUTH_URL` | `http://192.168.43.47:8080/auth/v1.0` | Authentication endpoint |
| `SWIFT_AUTH_VERSION` | `1` | `1` for temp auth, `2` for Keystone |
| `SWAUTH_URL` | `http://192.168.43.47:8080/auth/v2` | v2 authentication endpoint |
| `STORAGE_URL` | `http://192.168.43.47:8080/v1/` | Swift storage URL used by the public views |
| `BASE_URL` | `http://192.168.43.47:8000` | Public base URL used for redirects and temp URLs; leave empty to derive it from the request |

Example:

```bash
export DJANGO_SECRET_KEY="$(python -c 'import secrets; print(secrets.token_urlsafe(50))')"
export SWIFT_AUTH_URL="http://swift.example.com:8080/auth/v1.0"
export STORAGE_URL="http://swift.example.com:8080/v1/"
export BASE_URL="http://browser.example.com"
python manage.py runserver 127.0.0.1:8000
```

## Project structure

```
.
├── settings.py          # Reference Django settings (env-var driven)
├── urls.py              # URLconf for the browser
├── views.py             # Request handling for containers, objects and ACLs
├── forms.py             # Login, container, pseudofolder and ACL forms
├── utils.py             # Temp URL / HMAC helpers and listing utilities
├── templatetags/        # Template filters (dateconv, lastpart)
└── templates/           # Bootstrap 5 templates
```

## Notes

- Container ACLs, temporary URLs and public containers require an account with the matching Swift permissions.
- Temporary URLs need the account `X-Account-Meta-Temp-URL-Key` meta key; the app creates one automatically when the authenticated user is allowed to set it.
- Run behind HTTPS in production and set `DJANGO_DEBUG=0`.

## Credits

Based on [django-swiftbrowser](https://github.com/cschwede/django-swiftbrowser) by Christian Schwede, updated for Python 3, Django 5 and Bootstrap 5.

## License

Distributed under the same terms as the original django-swiftbrowser project (Apache License 2.0).
