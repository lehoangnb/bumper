#!/usr/bin/env python3
import logging

from aiohttp import web

from bumper import plugins
from bumper.models import *


class portal_api_appsvr(plugins.ConfServerApp):

    def __init__(self):
        self.name = "portal_api_appsvr"
        self.plugin_type = "sub_api"
        self.sub_api = "portal_api"

        self.routes = [
            web.route("*", "/appsvr/app.do", self.handle_appsvr_app, name="portal_api_appsvr_app"),
            web.route("*", "/appsvr/service/list", self.handle_appsvr_service_list, name="portal_api_appsvr_service_list"),
            web.route("*", "/appsvr/oauth_callback", self.handle_appsvr_oauth_callback, name="portal_api_appsvr_oauth_callback"),
            web.route("*", "/appsvr/notice/home", self.handle_appsvr_notice_home, name="portal_api_appsvr_notice_home"),
            web.route("*", "/appsvr/app/config", self.handle_appsvr_app_config, name="portal_api_appsvr_app_config"),
            web.route("*", "/microservice-recomend/userReminderResult/", self.handle_userReminderResult, name="portal_api_userReminderResult"),
        ]

        self.get_milli_time = bumper.ConfServer.ConfServer_GeneralFunctions().get_milli_time

    async def handle_appsvr_app(self, request):
            if not request.method == "GET":  # Skip GET for now
                try:

                    body = {}
                    postbody = {}
                    if request.content_type == "application/x-www-form-urlencoded":
                        postbody = await request.post()

                    else:
                        postbody = json.loads(await request.text())

                    todo = postbody["todo"]

                    if todo == "GetGlobalDeviceList":  # EcoVacs Home
                        bots = bumper.db_get().table("bots").all()
                        botlist = []
                        for bot in bots:
                            if bot["class"] != "":
                                b = bumper.bot_toEcoVacsHome_JSON(bot)
                                if (
                                    not b is None
                                ):  # Happens if the bot isn't on the EcoVacs Home list
                                    botlist.append(json.loads(b))

                        body = {
                            "code": 0,
                            "devices": botlist,
                            "ret": "ok",
                            "todo": "result",
                        }

                        return web.json_response(body)

                    #elif todo == "GetShareDeviceList":
                        # example response
                        # {
                        #     "code": 0,
                        #     "devices": [
                        #         {
                        #         "deviceName": "DEEBOT 900 Series (Cleaner Cleaner)",
                        #         "did": "did",
                        #         "icon": "https://portal-ww.ecouser.net/api/pim/file/get/5ba4a2cb6c2f120001c32839",
                        #         "mid": "ls1ok3",
                        #         "ownUsers": {
                        #             "isMe": true,
                        #             "nickname": "user@gmail.com",
                        #             "user": "cg****"
                        #         },
                        #         "resource": "wC3g",
                        #         "share": true,
                        #         "shareUsers": []
                        #         }
                        #     ],
                        #     "ret": "ok",
                        #     "todo": "result"
                        #     }

                        # if shared shareUsers
                        # "shareUsers": [
                        #             {
                        #                 "isMe": false,
                        #                 "nickname": "user@gmail.com",
                        #                 "status": "sharing",
                        #                 "user": "eafg****"
                        #             }
                        #             ]

                    #elif todo == "ShareDevice":
                        # example post
                        # {
                        # "todo": "ShareDevice",
                        # "accountType": "EMAIL",
                        # "auth": {
                        #     "realm": "ecouser.net",
                        #     "resource": "res",
                        #     "token": "token***",
                        #     "userid": "cg***",
                        #     "with": "users"
                        # },
                        # "country": "US",
                        # "did": "did",
                        # "resource": "wC3g",
                        # "username": "email to share to"
                        # }

                        #fail response (no user)
                        # {
                        # "todo": "result",
                        # "code": -3,
                        # "errno": -3,
                        # "ret": "fail"
                        # }

                        #success response
                        #{"ret":"ok","code":0,"todo":"result"}

                    #elif todo == "ShareUnRegisterDevice":
                    # example post
                    #  {
                        # "todo": "ShareUnRegisterDevice",
                        # "account": "email to share to",
                        # "auth": {
                        #     "realm": "ecouser.net",
                        #     "resource": "res",
                        #     "token": "toke",
                        #     "userid": "userid",
                        #     "with": "users"
                        # },
                        # "country": "US",
                        # "did": "did",
                        # "lang": "EN",
                        # "mid": "ls1ok3"
                        # }
                    # example response
                    # {
                        # "todo": "result",
                        # "code": 0,
                        # "data": {
                        #     "mailContent": "<!-- 邮件代码 --><div style=\"position: relative;\"><div style=\"font-size: 14px;font-family: Helvetica;padding: 65px 0;line-height: 150%;\"><p style=\"margin-bottom: 15px;\">Hey there,</p><p style=\"margin-bottom: 15px;\">\n\t\t\tCheck out my new awesome robot vacuum: <a href=\"#\" style=\"color: #1c95ea;text-decoration: none;\">DEEBOT 900 Series</a>!<br/>\n\t\t\tDownload the <strong>ECOVACS HOME</strong> App and sign up with your email: <a href=\"#\" style=\"color: #1c95ea;text-decoration: none;\">brian@bmartin.net</a>, so you and I can control this kick-ass robot together.</p><p style=\"margin-bottom: 15px;\">\n\t\t\tIOS: <span style=\"font-size:15px\"><a href=\"https://itunes.apple.com/us/app/ecovacs-home/id1329458504?l=zh&ls=1&mt=8\">https://itunes.apple.com/us/app/ecovacs-home/id1329458504?l=zh&amp;ls=1&amp;mt=8</a></span><br/>\n\t\t\tAndroid: <span style=\"font-size:15px\"><a href=\"https://play.google.com/store/apps/details?id=com.eco.global.app\">https://play.google.com/store/apps/details?id=com.eco.global.app</a></span></p><p style=\"margin-bottom: 15px;\">\n\t\t\tThis invitation is valid within 7 days.<br/>\n\t\t\tIf I&#39;m sending to the wrong person, please ignore this email.</p><p style=\"margin-bottom: 15px;\">Thank you.</p></div></div><!-- 邮件代码 -->",
                        #     "mailTitle": "I'm sharing my DEEBOT and you're invited!"
                        # },
                        # "ret": "ok"
                        # }


                except Exception as e:
                    logging.exception("{}".format(e))

            # Return fail for GET
            body = {"result": "fail", "todo": "result"}
            return web.json_response(body)

    async def handle_appsvr_service_list(self, request):
        try:
            # original urls comment out as they are sub sub domain, which the current certificate is not valid
            # using url, where the certs is valid
            # data = {
            #     "account": "users-base.dc-eu.ww.ecouser.net",
            #     "jmq": "jmq-ngiot-eu.dc.ww.ecouser.net",
            #     "lb": "lbo.ecouser.net",
            #     "magw": "api-app.dc-eu.ww.ecouser.net",
            #     "msgcloud": "msg-eu.ecouser.net:5223",
            #     "ngiotLb": "jmq-ngiot-eu.area.ww.ecouser.net",
            #     "rop": "api-rop.dc-eu.ww.ecouser.net"
            # }

            data = {
                "account": "users-base.ecouser.net",
                "jmq": "jmq-ngiot-eu.ecouser.net",
                "lb": "lbo.ecouser.net",
                "magw": "api-app.ecouser.net",
                "msgcloud": "msg-eu.ecouser.net:5223",
                "ngiotLb": "jmq-ngiot-eu.ecouser.net",
                "rop": "api-rop.ecouser.net"
            }

            body = {
                "code": 0,
                "data": data,
                "ret": "ok",
                "todo": "result"
            }

            return web.json_response(body)

        except Exception as e:
            logging.exception("{}".format(e))
    
    async def handle_appsvr_notice_home(self, request):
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
    
    async def handle_userReminderResult(self, request):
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
    
    async def handle_appsvr_app_config(self, request):
        try:
            body = {
                    "todo": "result",
                    "ret": "ok",
                    "code": 0,
                    "data": [
                        {
                            "resId": "614d73873d80d1deed8be299",
                            "code": "codepush_config",
                            "name": "",
                            "description": "",
                            "type": "jsonObject",
                            "content": {
                                "netDiagno": {
                                    "deploymentKey": {
                                        "production": "1YhT34XSJJ-iUPtrBsi-zXA1LPCyAtLjsEW7IU",
                                        "staging": "Cqn5Kl-UYcru2RYKN9xJvMHaA7lWAmd7d-vli",
                                        "current": "production",
                                    },
                                    "version": "1.0.0",
                                },
                                "robotDiscovery": {
                                    "deploymentKey": {
                                        "production": "z94xCOc2FnBqdw6IJMFvMoWFLALxVNGsK0wHuJ",
                                        "staging": "w3nVjj2mBV1JdO8tBO2JcU8EL4W6nBrv8KOVo",
                                        "current": "production",
                                    },
                                    "version": "1.0.0",
                                },
                                "language": {
                                    "deploymentKey": {
                                        "production": "mQ7b_ImAD5t_hapi17Dt_CK0ZU1nArKrTYdCTI",
                                        "staging": "IPbEkwK4wD9MCzWtncXQ8C0lDdLQxOMn13Owg",
                                        "current": "production",
                                    },
                                    "version": "1.0.0",
                                },
                                "winbot": {
                                    "deploymentKey": {
                                        "production": "QEdpHlrNp1ANHhYFbEJ63dYo1bcsZCShQ9H938",
                                        "staging": "uYmbjPDsvnfIBjjY9pM0PdESrZX8_QxMpm-bH",
                                        "current": "production",
                                    },
                                    "version": "1.0.0",
                                },
                                "beluga": {
                                    "deploymentKey": {
                                        "production": "vhaH5f2nNpKiXPFDhVq6yf4gr6xFGAOKoMGTFT",
                                        "staging": "RT1aLYD7YwQms9vs539Qn5GjRlExVWeMTOHeF",
                                    },
                                    "version": "1.0.0",
                                },
                                "hwPush": {
                                    "deploymentKey": {
                                        "production": "4cPMrbntK2vbs-KRgsrJq4HI0W-hrTHP1BMTKq",
                                        "staging": "dXgPCPco60Fc_JlZ5S_bS0ZanhlaNiU9elFaj",
                                        "current": "production",
                                    },
                                    "version": "1.0.0",
                                },
                                "t10More": {
                                    "deploymentKey": {
                                        "production": "RSYAx668chaf0tpKvf1kJNaVJmDzi4g83wsg78",
                                        "staging": "yQeevYX5q1yVhr_dH0VwKNJ3x3iDBSxJ-E91G",
                                        "current": "production",
                                    },
                                    "version": "1.0.0",
                                },
                                "test20": {
                                    "deploymentKey": {
                                        "production": "n1MBCZHFWVi3PFdxg-u6N7yF6CStEXtlKms3O",
                                        "staging": "vCmfAvE-g-OkOvLm8ckIfjLwf1c9a-fBGI6u2",
                                        "current": "production",
                                    },
                                    "version": "1.0.0",
                                },
                                "at90": {
                                    "deploymentKey": {
                                        "production": "1W2Lw4KvqTz0D-UMxzfZSEcv2yWpoD7SZyGzb4",
                                        "staging": "bokwAmqkL-svCnwI8Fd1pGSHBSf-aBoXWtNyi",
                                        "current": "production",
                                    },
                                    "version": "1.0.0",
                                },
                                "bruceMore": {
                                    "deploymentKey": {
                                        "production": "P5sN80W6TdO5nQ63CJWvtTgnu-BKYqxQmf8IEi",
                                        "staging": "1FXFufgsGXUcHc2F7eLWPPDXDsVySG9sj5VKc",
                                        "current": "production",
                                    },
                                    "version": "1.0.0",
                                },
                                "furniture": {
                                    "deploymentKey": {
                                        "production": "VKfJlwYCG58sJN3FfCjYGqRd2M81HCIn2kOBrw",
                                        "staging": "M7lyba6OXxVBG_KrkIgbv569Jnwz6V1gdk0oA",
                                        "current": "production",
                                    },
                                    "version": "1.0.0",
                                },
                                "bruce3dRes": {
                                    "deploymentKey": {
                                        "production": "uOtNaTLAbWAFiQhovEqW4nyhvUbSxFNF92vdiV",
                                        "staging": "4mm6F3Jak4JtMwO2AMHlbTHElUOMWZd_IzL5P",
                                        "current": "production",
                                    },
                                    "version": "2.1.4",
                                },
                                "t10H5": {
                                    "deploymentKey": {
                                        "production": "mackERM5dTh8cqiAk9MEBuRhdgLEytf1emmE4H",
                                        "staging": "f93aQ5QrspoyG5vYvPTICrfmS65YJVNFuNJ0o",
                                        "current": "production",
                                    },
                                    "version": "1.0.0",
                                },
                                "x1proH5": {
                                    "deploymentKey": {
                                        "production": "Wt3wZa8Hs69dbZgtNXsiNVcda9P-GBSBDm4lDw",
                                        "staging": "UvSn3tgPRYfmhwT7YOwP4WO5Us6HKC-sq91HS",
                                        "current": "production",
                                    },
                                    "version": "1.0.0",
                                },
                                "andyproH5": {
                                    "deploymentKey": {
                                        "production": "SmTGB14wfXJnTZ0iHh03tEq83S9j6vK_B0zI9s",
                                        "staging": "zhiPemGhbl0FV3V8_kBY9luOBgLd55YwYuImG",
                                        "current": "production",
                                    },
                                    "version": "1.0.0",
                                },
                            },
                        }
                    ],
                }

            return web.json_response(body)

        except Exception as e:
            logging.exception("{}".format(e))
    
    async def handle_appsvr_oauth_callback(self, request):
        try:
            token = bumper.token_by_authcode(request.query["code"])
            oauth = bumper.user_add_oauth(token["userid"])
            body = {
                "code": 0,
                "data": oauth.toResponse(),
                "ret": "ok",
                "todo": "result"
            }

            return web.json_response(body)

        except Exception as e:
            logging.exception("{}".format(e))
    


plugin = portal_api_appsvr()
