REM Launcher VBScript - Runs YouTube Downloader without showing console window
REM Uses custom icon if available

Dim objShell, objFSO, strPath, strPythonPath, strIconPath

Set objShell = CreateObject("WScript.Shell")
Set objFSO = CreateObject("Scripting.FileSystemObject")

' Get the current directory
strPath = objFSO.GetParentFolderName(WScript.ScriptFullName)

' Find Python in the system
strPythonPath = "python.exe"

' Check for icon file
strIconPath = strPath & "\YouTube_Downloader.ico"
If Not objFSO.FileExists(strIconPath) Then
    strIconPath = ""
End If

' Change to the script directory
objShell.CurrentDirectory = strPath

' Run Python script without showing console (0 = hidden window)
On Error Resume Next
objShell.Run strPythonPath & " Downloadyt.py", 0, False

If Err.Number <> 0 Then
    ' If Python not in PATH, show error
    MsgBox "Erreur: Impossible de lancer l'application." & vbCrLf & "Assurez-vous que Python est installé et dans le PATH.", vbCritical, "YouTube Downloader - Erreur"
End If
