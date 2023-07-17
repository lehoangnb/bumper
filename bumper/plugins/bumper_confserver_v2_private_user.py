#!/usr/bin/env python3
import asyncio
from aiohttp import web
from bumper import plugins
import logging
import bumper
from bumper.models import *
from bumper import plugins
from datetime import datetime, timedelta


class v2_private_user(plugins.ConfServerApp):

    def __init__(self):

        self.name = "v2_private_user"
        self.plugin_type = "sub_api"                
        self.sub_api = "api_v2"

        authhandler = bumper.ConfServer.ConfServer_AuthHandler()
        
        self.routes = [
            web.route("*", "/private/{country}/{language}/{devid}/{apptype}/{appversion}/{devtype}/{aid}/user/checkLogin", authhandler.login, name="v2_user_checkLogin"),
            web.route("*","/private/{country}/{language}/{devid}/{apptype}/{appversion}/{devtype}/{aid}/message/hasMoreUnReadMsg", self.handle_hasMoreUnReadMsg, name="v2_hasMoreUnReadMsg"),
            web.route("*","/private/{country}/{language}/{devid}/{apptype}/{appversion}/{devtype}/{aid}/message/moduleConfiguration", self.handle_hasMoreUnReadMsg, name="v2_moduleConfiguration"),
            web.route("*","/private/{country}/{language}/{devid}/{apptype}/{appversion}/{devtype}/{aid}/message/waterfallFlow", self.handle_hasMoreUnReadMsg, name="v2_waterfallFlow"),
        ]

        self.get_milli_time = bumper.ConfServer.ConfServer_GeneralFunctions().get_milli_time
        
    async def handle_hasMoreUnReadMsg(self, request):
        try:
            body = {
                "code": 0,
                "data": [],
                "ret": "ok",
                "todo": "result"
            }

            return web.json_response(body)

        except Exception as e:
            logging.exception("{}".format(e))

plugin = v2_private_user()

