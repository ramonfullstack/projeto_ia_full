from typing import Annotated

from fastapi import Depends

from aios_api.config.settings import Settings, get_settings

SettingsDep = Annotated[Settings, Depends(get_settings)]
