# 04. Setup Guide (Kali + GoPhish + Mailpit + Thunderbird)

All steps run in the closed lab. Machines (reuse your `labnet` VMs):

| VM | Role | IP |
|---|---|---|
| `attacker` (Kali) | GoPhish, Mailpit, analysis scripts | 10.10.10.10 |
| `participant` (the `Kali-Sensor` clone is fine) | Thunderbird and a browser for participants | 10.10.10.20 |

Take a snapshot of both before you start. Put the project folder on `attacker` (`git clone` your repo or unzip it).

## 1. Install Mailpit (the local mail catcher) on `attacker`

The Mailpit documentation gives this installer for Linux, which installs `mailpit` into `/usr/local/bin`:

```bash
sudo sh < <(curl -sL https://raw.githubusercontent.com/axllent/mailpit/develop/install.sh)
```

(If you prefer to inspect it first, download the script, read it, then run it. You can also download a static binary from the Mailpit releases page.)

Check the options your version supports, especially the POP3 ones:

```bash
mailpit --help | grep -i -E "smtp|listen|pop3"
```

Start it (leave this terminal open). SMTP on localhost only, web inbox and POP3 on all interfaces of the lab:

```bash
mailpit --smtp 127.0.0.1:1025 --listen 0.0.0.0:8025 --pop3 0.0.0.0:1110
```

If `--pop3` is not accepted, use the exact flag name that `--help` shows. Defaults per the docs: SMTP 1025, web 8025. Open `http://127.0.0.1:8025` in the browser to see the (empty) inbox.

**Evidence:** `01-mailpit-running.png` (terminal output and the empty inbox).

## 2. Install GoPhish on `attacker`

```bash
mkdir -p ~/gophish && cd ~/gophish
wget https://github.com/gophish/gophish/releases/download/v0.12.1/gophish-v0.12.1-linux-64bit.zip
unzip gophish-v0.12.1-linux-64bit.zip
chmod +x gophish
nano config.json
```

v0.12.1 is the latest release at the time of writing (asset `gophish-v0.12.1-linux-64bit.zip`). Edit `config.json`:

- `admin_server.listen_url`: keep `127.0.0.1:3333` (the admin panel is reachable only from this machine).
- `phish_server.listen_url`: change `0.0.0.0:80` to `0.0.0.0:8080`, so it does not clash with other web servers and does not need root.
- Restrict the file: `chmod 600 config.json` (it holds database settings).

Run it and read the start-up text carefully:

```bash
./gophish
```

On first run it prints a line like *"Please login with the username admin and the password ..."*. Copy the password. Browse to **https://127.0.0.1:3333** (accept the self-signed certificate warning), log in as `admin`, and set a new password when asked.

**Evidence:** `02-gophish-first-login.png`. Blur the generated password before you save the screenshot into the repo.

## 3. Prepare the participant VM

On `participant`:

```bash
sudo apt update && sudo apt install -y thunderbird
```

Open Thunderbird and add an account:
- Your name: `P01`, Email: `p01@eselsa-lab.example`, no password needed for setup.
- Incoming: **POP3**, server `10.10.10.10`, port `1110`, no SSL, authentication "Normal password".
- Username `p01`, any password. If Mailpit rejects this, check the POP3 options in `mailpit --help`.
- Outgoing (SMTP) can stay unconfigured. Participants do not need to reply in the app.

If Thunderbird is awkward, participants can instead use the browser inbox at `http://10.10.10.10:8025`. Either way works; Thunderbird lets them inspect the full headers with *View > Headers > All* or `Ctrl+U`.

**Evidence:** `03-thunderbird-account.png`.

## 4. Configure GoPhish

In the GoPhish web panel:

### 4.1 Sending profile
- Name: `Mailpit lab relay`
- From: `IT Helpdesk <helpdesk@eselsa-it-support.example>` (changed per scenario by editing the profile or using one profile per scenario)
- Host: `127.0.0.1:1025`, username and password empty, tick **Ignore Certificate Errors**.
- Add a custom header: `X-Phishing-Simulation` = `true`. Real organisations use this so the security team can recognise and allow-list their own exercises.
- Click **Send Test Email** to your Mailpit address and check it arrives in the Mailpit inbox.

### 4.2 Users and groups
- Create a group `Participants` with **anonymous** entries: first name `P01`, last name blank, email `p01@eselsa-lab.example`; repeat for each participant. No real names or emails.

### 4.3 Email templates
For each file in `templates/` (S1 to S5): *Email Templates > New Template*, then
- Name it like the scenario, e.g. `S1 IT password expiry`.
- Subject: copy it from the comment at the top of the file.
- Use **Import Email** or paste the HTML in the HTML tab. Tick **Add Tracking Image**.
- For S4, also attach the QR image (see doc 05).

### 4.4 Landing page
- *Landing Pages > New Page*: name `Awareness landing`. Paste `templates/landing/index.html` into the HTML tab.
- **Leave "Capture Submitted Data" and "Capture Passwords" unticked.**

### 4.5 Campaign (one per scenario)
- *Campaigns > New Campaign*: name `S1 password expiry`, choose the template, landing page `Awareness landing`, the sending profile, group `Participants`.
- **URL:** `http://10.10.10.10:8080` (the address participants' VM can reach).
- Launch date: now. Send one campaign per scenario in the session order (see doc 06).

**Evidence:** `04-gophish-sending-profile.png`, `05-gophish-landing-page-no-capture.png`, `06-gophish-campaign-config.png`.

## 5. Test end to end (dry run with yourself)
Run S5 only, to yourself (a participant ID you control). Confirm: the email appears in Mailpit and Thunderbird; opening it shows as *Email Opened* in the campaign; clicking its link shows *Clicked Link* and the awareness page. Then delete the dry-run campaign.

## 6. Troubleshooting

| Problem | Fix |
|---|---|
| Test email fails | Mailpit is not running, or Host is not `127.0.0.1:1025`. |
| GoPhish page not loading | Use `https://` and accept the certificate warning. Check `./gophish` is still running. |
| Link in the email does not open | The campaign URL must use an address the participant VM can reach (`10.10.10.10:8080`), and `phish_server` must listen on 0.0.0.0. |
| No "Email Opened" events | Opens only register when images load; Thunderbird blocks remote images by default. Allow remote content for the exercise, or rely on clicks and the answer sheets. |
| Thunderbird cannot connect | Wrong POP3 port or Mailpit started without POP3. Re-check the `--help` output. |
