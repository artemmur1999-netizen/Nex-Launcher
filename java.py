import winreg

def GetJavaPath():
    keys = [
        r"SOFTWARE\JavaSoft\JDK",
        r"SOFTWARE\JavaSoft\JRE",
        r"SOFTWARE\JavaSoft\Java Runtime Environment"
    ]

    for key_path in keys:
        try:
            with winreg.OpenKey(
                winreg.HKEY_LOCAL_MACHINE,
                key_path
            ) as key:
                version = winreg.QueryValueEx(
                    key, "CurrentVersion"
                )[0]

            with winreg.OpenKey(
                winreg.HKEY_LOCAL_MACHINE,
                key_path + "\\" + version
            ) as key:
                path = winreg.QueryValueEx(
                    key, "JavaHome"
                )[0]

            return path + r"\bin\java.exe"

        except (FileNotFoundError, OSError):
            continue

    return None