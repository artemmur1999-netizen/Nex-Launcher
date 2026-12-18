from tkinter import messagebox, simpledialog
from mcapi import Launcher

def ShowError(text) -> None:
    messagebox.showerror(
        "Launcher",
        text
    )

def AskText(prompt, iv) -> str:
    text = simpledialog.askstring(
        "Launcher",
        prompt,
        initialvalue=iv
    )

    return text if text is not None else iv

class Api:
    class DB:
        class NickName:
            @staticmethod
            def Read() -> str:
                return Launcher.DataBase.NickName.Read()

            @staticmethod
            def Write() -> None:
                text = AskText(
                    "Write your new Nickname.",
                    Api.DB.NickName.Read()
                )
                Launcher.DataBase.NickName.Write(text)

        class UUID:
            @staticmethod
            def Read() -> str:
                return Launcher.DataBase.UUID.Read()

            @staticmethod
            def Write() -> None:
                text = AskText(
                    "Write your Minecraft UUID.",
                    Api.DB.UUID.Read()
                )
                Launcher.DataBase.UUID.Write(text)

        class Token:
            @staticmethod
            def Read() -> str:
                return Launcher.DataBase.Token.Read()

            @staticmethod
            def Write() -> None:
                text = AskText(
                    "Write your Minecraft Token.",
                    Api.DB.Token.Read()
                )
                Launcher.DataBase.Token.Write(text)

        Versions: list = Launcher.Versions

    @staticmethod
    def RunGame(version, mod="vanilla") -> None:
        try:
            Launcher.RunGame(version, mod)
        except Exception as e:
            ShowError("Game Crashed!\n" \
            f"{e}")