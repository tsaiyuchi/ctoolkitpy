#--- basic package --- --- ---
import logging

#--- advanced package --- --- ---
from importlib import metadata
import types


class CtkLog:

    @classmethod
    def _resolve_key(cls, target) -> str:
        if target is None: return '' #空字串交給 logging 處理：logging.getLogger('') 本身就等同拿 root logger
        if isinstance(target, str): return target

        pkg_to_dist = metadata.packages_distributions()
        if isinstance(target, type):
            module_name = target.__module__
        elif isinstance(target, types.ModuleType): #新增模組情況
            module_name = target.__name__
        elif hasattr(target, "__class__"):
            #package也有 __class__ 所以要放在 types.ModuleType 之後
            module_name = target.__class__.__module__
        else: raise Exception('Error target')

        dist = pkg_to_dist.get(module_name.split('.')[0])
        return '' if dist is None else dist[0]

    @classmethod
    def get_create(cls, target=None) -> logging.Logger:
        me = cls
        #key 解析規則不變，logger 的建立/快取直接交給 logging 自己的 manager
        logger = logging.getLogger(me._resolve_key(target))
        logger.propagate = True #明確表達意圖：訊息要往上傳到 root，讓 add_event_global 掛的 handler 收得到
        return logger

    @classmethod
    def info(cls, message:str=None, target=None, exception:Exception=None):
        cls.get_create(target).info(message, exc_info=exception)
    @classmethod
    def info_ex(cls, exception:Exception, target:object=None, message:str=None):
        cls.get_create(target).info(message, exc_info=exception)

    @classmethod
    def warning(cls, message:str=None, target=None, exception:Exception=None):
        cls.get_create(target).warning(message, exc_info=exception)
    @classmethod
    def warning_ex(cls, exception:Exception, target:object=None, message:str=None):
        cls.get_create(target).warning(message, exc_info=exception)

    @classmethod
    def error(cls, message:str=None, target=None, exception:Exception=None):
        cls.get_create(target).error(message, exc_info=exception)
    @classmethod
    def error_ex(cls, exception:Exception, target:object=None, message:str=None):
        cls.get_create(target).error(message, exc_info=exception)

    @classmethod
    def add_event(cls, handler:logging.Handler, target=None):
        cls.get_create(target).addHandler(handler)

    @classmethod
    def add_event_global(cls, handler:logging.Handler):
        #掛在 root logger：靠 propagation，連未來才建立的 logger（只要沒關掉 propagate）都會自動傳上來
        logging.getLogger().addHandler(handler)