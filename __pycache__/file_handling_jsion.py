import json
from textwrap import indent
a={
    "testing.automaticallyOpenPeekViewDuringAutoRun": 'true',
    "testing.followRunningTest":' true',
    "terminal.integrated.focusAfterRun": "terminal",
    "code-runner.saveFileBeforeRun": 'true',
    "code-runner.saveAllFilesBeforeRun": 'true',
    "code-runner.runInTerminal": 'true'
}
with open("C:\\Users\\Lenovo\\Documents\\newpython\\__pycache__\\game.json","w") as pg:
 
  pg.write(json.dumps(a,indent=3))

 