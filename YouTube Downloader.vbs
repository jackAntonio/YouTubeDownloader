REM Launcher VBScript - Runs Python script without showing console window

Dim objShell, objFSO, strPath, strPythonPath

Set objShell = CreateObject("WScript.Shell")
Set objFSO = CreateObject("Scripting.FileSystemObject")

' Get the current directory
strPath = objFSO.GetParentFolderName(WScript.ScriptFullName)

' Try to find Python in the system
strPythonPath = "python.exe"

' Change to the script directory
objShell.CurrentDirectory = strPath

' Run Python script without showing console (0 = hidden window)
objShell.Run strPythonPath & " Downloadyt.py", 0, False

' If it fails, show error message
If Err.Number <> 0 Then
    MsgBox "Erreur: Impossible de lancer l'application." & vbCrLf & "Assurez-vous que Python est installé et dans le PATH.", vbCritical, "YouTube Downloader"
End If
