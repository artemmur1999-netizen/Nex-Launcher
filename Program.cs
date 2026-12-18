using System;
using System.Diagnostics;
using System.IO;

namespace NexLauncher
{
    internal static class Program
    {
        [STAThread]
        static void Main(string[] args)
        {
            string baseDir = AppDomain.CurrentDomain.BaseDirectory;
            string pythonExe = Path.Combine(baseDir, "runtime", "pythonw.exe");
            string scriptPath = Path.Combine(baseDir, "source", "main.py");

            string extraArgs = args.Length > 0 ? " " + string.Join(" ", args) : "";

            ProcessStartInfo startInfo = new ProcessStartInfo
            {
                FileName = pythonExe,
                Arguments = string.Format("\"{0}\"{1}", scriptPath, extraArgs),
                WorkingDirectory = baseDir,
                UseShellExecute = false,
                CreateNoWindow = true
            };

            try
            {
                Process.Start(startInfo);
            }
            catch (Exception ex)
            {
                System.Windows.Forms.MessageBox.Show(
                    "Не удалось запустить приложение:\n" + ex.Message,
                    "Ошибка запуска",
                    System.Windows.Forms.MessageBoxButtons.OK,
                    System.Windows.Forms.MessageBoxIcon.Error
                );
            }
        }
    }
}
