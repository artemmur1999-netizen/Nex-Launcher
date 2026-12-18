from random import randint
from uiapi import Api
import threading
import eel
import os

os.chdir(os.path.dirname(__file__))

eel.init("UI")

@eel.expose
def GetVersions():
    return Api.DB.Versions

@eel.expose
def RunGame(version, mod="vanilla"):
    threading.Thread(
        target=Api.RunGame,
        args=(version, mod),
        daemon=True
    ).start()

@eel.expose
def GetNickName():
    return Api.DB.NickName.Read()

@eel.expose
def ChangeNickName():
    Api.DB.NickName.Write()

@eel.expose
def GetToken():
    return Api.DB.Token.Read()

@eel.expose
def ChangeToken():
    Api.DB.Token.Write()

@eel.expose
def GetUUID():
    return Api.DB.UUID.Read()

@eel.expose
def ChangeUUID():
    Api.DB.UUID.Write()

eel.start(
    "index.html",
    mode="edge",
    port=randint(1080, 10000),
    size=(800, 600)
)