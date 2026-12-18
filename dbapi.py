
import minecraft_launcher_lib as mcl
import json
import os

class Data:
    @staticmethod
    def Versions() -> list:
        vers = []
        for i in mcl.utils.get_version_list():
            if i["type"] == "release":
                vers.append(i["id"])
        return vers

    AppData: str = os.path.join(
        os.getenv("APPDATA"),
        ".NexLauncher"
    )

    MinecraftData: str = os.path.join(
        AppData,
        ".minecraft"
    )

    UserData: str = os.path.join(
        AppData,
        "UserData.json"
    )

class DataBasic:
    @staticmethod
    def Read(key) -> str:
        with open(Data.UserData, "r") as f:
            data = json.load(f)
        return data.get(key)

    @staticmethod
    def Write(key, value) -> None:
        with open(Data.UserData, "r") as f:
            data = json.load(f)

        data[key] = value

        with open(Data.UserData, "w") as f:
            json.dump(data, f)

class DB:
    Versions: list = Data.Versions()
    MinecraftData: str = Data.MinecraftData

    class UserData:
        class NickName:
            @staticmethod
            def Read() -> str:
                return DataBasic.Read("NickName")

            @staticmethod
            def Write(value) -> None:
                DataBasic.Write("NickName", value)

        class UUID:
            @staticmethod
            def Read() -> str:
                return DataBasic.Read("UUID")

            @staticmethod
            def Write(value) -> None:
                DataBasic.Write("UUID", value)

        class Token:
            @staticmethod
            def Read() -> str:
                return DataBasic.Read("Token")

            @staticmethod
            def Write(value) -> None:
                DataBasic.Write("Token", value)

os.makedirs(Data.AppData, exist_ok=True)
os.makedirs(DB.MinecraftData, exist_ok=True)

if not os.path.exists(Data.UserData):
    with open(Data.UserData, "w") as f:
        json.dump({
            "NickName": "",
            "UUID": "",
            "Token": ""
        }, f)
