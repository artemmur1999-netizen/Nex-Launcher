import minecraft_launcher_lib as mcl
from java import GetJavaPath
import subprocess as sub
from dbapi import DB
import psutil
import uuid

class Launcher:
    Versions: list = DB.Versions
    MinecraftData: str = DB.MinecraftData
    DataBase: DB.UserData = DB.UserData

    InstallCallbacks: dict = {
                        "setMax": lambda *args, **kwargs: print(*args, **kwargs),
                        "setStatus": lambda *args, **kwargs: print(*args, **kwargs),
                        "setProgress": lambda *args, **kwargs: print(*args, **kwargs)
                    }

    @staticmethod
    def GetRam(id) -> int | None:
        CurrentRam = int(
            psutil.virtual_memory().available / (1024**2)
        )

        chunks = id.split(".")
        try:
            major = int(chunks[0])
            minor = int(chunks[1])
        except:
            return None

        mem = None

        if major >= 27:
            mem = None
        elif major == 26:
            if minor >= 4:
                mem = None
            else:
                mem = 4 * 1024
        elif major == 1:
            if minor >= 19:
                mem = 4 * 1024
            elif minor >= 14:
                mem = 3 * 1024
            else:
                mem = 2 * 1024
        else:
            mem = 2 * 1024

        if CurrentRam < 512:
            raise MemoryError("Not enough RAM available.")

        if mem is None:
            mem = None
        else:
            mem = min(mem, CurrentRam)

        return mem

    @staticmethod
    def Install(version, mod="vanilla") -> str:
        if mod == "vanilla":
            mcl.install.install_minecraft_version(
                version,
                Launcher.MinecraftData,
                Launcher.InstallCallbacks
            )

            return version
        else:
            mod = mcl.mod_loader.get_mod_loader(mod)
            LoaderVersion = mod.get_loader_versions(
                version, True
            )

            if not LoaderVersion:
                raise OSError("No compatible loader versions for Minecraft")
            else:
                LoaderVersion = LoaderVersion[0]

            java = GetJavaPath()
            if not java:
                raise FileNotFoundError("Please install java.")
            
            return mod.install(
                version,
                Launcher.MinecraftData,
                loader_version=LoaderVersion,
                java=java,
                callback=Launcher.InstallCallbacks
            )

    @staticmethod
    def RunGame(version, mod="vanilla") -> None:
        id = Launcher.Install(version, mod)

        ram = Launcher.GetRam(version)
        jvmArgs = []

        if ram:
            jvmArgs.append(f"-Xmx{ram}M")
            jvmArgs.append(f"-Xms{int(ram / 1.5)}M")

        UserName = DB.UserData.NickName.Read() or "Player"
        Token = DB.UserData.Token.Read() or "Unknown"
        UUID = DB.UserData.UUID.Read() or str(uuid.uuid5(
            uuid.NAMESPACE_DNS,
            "Unknown"
        ))

        options = {
            "username": UserName,
            "token": Token,
            "uuid": UUID,
            "jvmArguments": jvmArgs
        }

        commands = mcl.command.get_minecraft_command(
            id,
            Launcher.MinecraftData,
            options
        )

        process = sub.Popen(
            commands,
            creationflags=sub.CREATE_NO_WINDOW,
            cwd=Launcher.MinecraftData
        )

        process.wait()

        if process.returncode != 0:
            raise ChildProcessError("Unknown Error happened.")