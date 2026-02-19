REM Hidden VBScript launcher for the YouTube Downloader
REM This creates a shortcut and launches the app without a visible console

Set oWS = WScript.CreateObject("WScript.Shell")
sLinkFile = oWS.SpecialFolders("Desktop") & "\YouTube Downloader.lnk"
Set oLink = oWS.CreateObject("WScript.Shell").CreateShortcut(sLinkFile)
oLink.TargetPath = "%cd%\YouTube Downloader.vbs"
oLink.WorkingDirectory = "%cd%"
oLink.Description = "YouTube Downloader - Download videos from YouTube"
oLink.Save
