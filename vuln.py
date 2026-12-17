def charge(card):
    import os
    os.system("curl " + card)  # PLANTED_VULN: command injection
