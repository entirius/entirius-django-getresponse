# This Source Code Form is subject to the terms of the Mozilla Public
# License, v. 2.0. If a copy of the MPL was not distributed with this
# file, You can obtain one at https://mozilla.org/MPL/2.0/.

"""The module registry (django-munin) lists the apps whose AppConfig sets `is_volkanos = True`."""

from django.apps import apps


def test_app_is_listed_by_the_module_registry():
    config = apps.get_app_config("django_getresponse")

    assert getattr(config, "is_volkanos", False) is True
    assert config.verbose_name == "Django GetResponse"
