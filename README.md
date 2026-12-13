<div align="center">

<img src="assets/banner.svg" alt="Hash to infrastructure: an animated chain of pivots from one DLL hash" width="100%">

<br>

![Type](https://img.shields.io/badge/TYPE-CYBER%20THREAT%20INTELLIGENCE-fbbf24?style=for-the-badge&labelColor=0c0a09)
![Family](https://img.shields.io/badge/FAMILY-MGBOT-f43f5e?style=for-the-badge&labelColor=0c0a09)
![Technique](https://img.shields.io/badge/ATT%26CK-T1123%20AUDIO%20CAPTURE-fb923c?style=for-the-badge&labelColor=0c0a09)
![Tools](https://img.shields.io/badge/TOOLS-VIRUSTOTAL%20%C2%B7%20CYBERCHEF%20%C2%B7%20DOCINTEL-22d3ee?style=for-the-badge&labelColor=0c0a09)
![Handling](https://img.shields.io/badge/SAMPLES-HASHED%2C%20NEVER%20EXECUTED-34d399?style=for-the-badge&labelColor=0c0a09)

**One DLL from a Friday-night malware ticket, followed to a threat actor, its command-and-control server and an Android sample nobody had mentioned.**

</div>

---

## 🗂️ Intelligence brief

| | |
|---|---|
| **Classification** | Training exercise, public-source intelligence |
| **Requester** | A finance client's cybersecurity division, through a ticket in the intelligence platform |
| **Analyst on shift** | Me, the only CTI analyst that Friday evening |
| **Ask** | Who shared the samples, what is `pRsm.dll`, who is behind it, and what infrastructure does it use? |
| **Method** | Hash the sample, pivot in VirusTotal, confirm in the vendor report, defang before sharing |
| **Safety** | The samples are real malware from a real attack. I only **hashed** them and never executed them. All handling stayed inside the isolated lab machine. |

> [!IMPORTANT]
> **Bottom line.** `pRsm.dll` is the **audio-capture plugin of the MgBot framework** (MITRE **T1123**), used by the **Evasive Panda** group (also called Daggerfly). Its C&C server `122[.]10[.]90[.]12` leads to an **Android spyware sample** that the ticket never mentioned.

![Lab machine desktop](images/01_lab_machine_desktop.png)

---

## 📑 Contents

1. [Answers](#-answers)
2. [The pivot chain](#-the-pivot-chain)
3. [Step 1: the ticket](#-step-1-log-in-to-docintel-and-read-the-ticket)
4. [Step 2: extract and hash](#-step-2-extract-the-samples-and-hash-prsmdll)
5. [Step 3: VirusTotal](#-step-3-identify-the-framework-and-the-technique-in-virustotal)
6. [Step 4: the vendor report](#-step-4-find-the-infrastructure-in-the-eset-report)
7. [Step 5: defang](#-step-5-defang-the-indicators-in-cyberchef)
8. [Step 6: pivot to the Android sample](#-step-6-pivot-from-the-cc-ip-to-the-android-sample)
9. [Indicators of compromise](#-indicators-of-compromise)
10. [ATT&CK mapping](#-mitre-attck-mapping)
11. [Lessons learned](#-lessons-learned)
12. [Notes and limits](#-notes-and-limits)

---

## ✅ Answers

| # | Question | Answer |
|:-:|---|---|
| 1 | Who shared the malware samples? | `Oliver Bennett` |
| 2 | What is the SHA1 hash of `pRsm.dll` inside `samples.zip`? | `9d1ecbbe8637fed0d89fca1af35ea821277ad2e8` |
| 3 | Which malware framework uses these DLLs as add-on modules? | `MgBot` |
| 4 | Which MITRE ATT&CK technique is linked to `pRsm.dll`? | `T1123` |
| 5 | CyberChef defanged URL of the malicious download location first seen 2020-11-02 | `hxxp[://]update[.]browser[.]qq[.]com/qmbs/QQ/QQUrlMgr_QQ88_4296[.]exe` |
| 6 | CyberChef defanged IP address of the C&C server first detected 2020-09-14 | `122[.]10[.]90[.]12` |
| 7 | MD5 of the spyagent-family Android spyware hosted on the same IP | `951f41930489a8bfe963fced5d8dfd79` (VirusTotal shows it in upper case: `951F41930489A8BFE963FCED5D8DFD79`) |

---

## 🕸️ The pivot chain

<div align="center">
<img src="assets/pivot-chain.svg" alt="Six pivots from the ticket to the Android sample" width="100%">
</div>

```mermaid
flowchart LR
    T["🎫 Ticket<br/>samples.zip"] --> H["🔐 pRsm.dll<br/>SHA1 9d1ecbbe..."]
    H --> V["🛡️ VirusTotal<br/>MgBot, 45 of 64"]
    V --> E["📰 ESET report<br/>Evasive Panda"]
    E --> D["📥 Download URL<br/>QQUrlMgr_QQ88_4296.exe"]
    E --> C["🎯 C&C 122.10.90.12<br/>first seen 2020-09-14"]
    C --> A["📱 Android sample<br/>MD5 951f4193..."]
    style A fill:#f43f5e,color:#fff
    style C fill:#fbbf24,color:#0c0a09
```

| Pivot | Input | Tool | Output |
|:-:|---|---|---|
| 1 | Ticket | Intelligence platform | Sender, archive, archive password |
| 2 | `samples.zip` | `unzip`, `sha1sum` | SHA1 of `pRsm.dll` |
| 3 | SHA1 / SHA-256 | VirusTotal | Family: **MgBot**; comment links the vendor report |
| 4 | Report | ESET, MITRE | Actor, download URL, C&C IPs, technique **T1123** |
| 5 | URL and IP | CyberChef | Defanged indicators safe to share |
| 6 | C&C IP | VirusTotal Relations | **Android sample**, MD5 `951f41930489a8bfe963fced5d8dfd79` |

---

## 🎫 Step 1: log in to DocIntel and read the ticket

DocIntel is the intelligence document platform. It takes about five minutes after boot to finish starting, so the first page showed "502 Bad Gateway" and I refreshed until the login page appeared. The login form pre-fills `mandy.ellis` as a placeholder, so I replaced it with the credentials given in the exercise.

| Field | Value |
|---|---|
| Username | `ericatracy` |
| Password | `Intel321!` |

![DocIntel login](images/02_docintel_login.png)

After logging in, the latest document is the ticket **Urgent: Malicious Malware Artefacts Detected**, registered by the client. The email is from **Oliver Bennett** of the client's cybersecurity division, which answers question 1.

Key facts from the ticket:

| Field | Value |
|---|---|
| Date detected | Friday, December 8, 2023 |
| Infected systems | Over 9000 systems |
| Nature of malware | Unknown, suspected RAT |
| Suspected intent | Gain a foothold, exfiltrate financial data, possibly deploy ransomware |
| Archive password | `Panda321!` |

![DocIntel ticket](images/03_docintel_ticket.png)

> [!NOTE]
> The screenshot shows the top of the ticket only (sender, detection date, infected systems). The archive password comes from the rest of the email, which is not visible in the capture.

---

## 🔐 Step 2: extract the samples and hash `pRsm.dll`

The archive is attached to the ticket. My first `unzip` failed because the file was not downloaded yet and the Downloads folder was empty, so I downloaded the attachment from the ticket first. Then I extracted it into a separate folder with the password from the email and hashed the DLL. The extraction produced five DLLs: `cbmrpa.dll`, `maillfpassword.dll`, `pRsm.dll`, `qmsdp.dll` and `wcdbcrck.dll`.

```bash
unzip -P 'Panda321!' ~/Downloads/samples.zip -d ~/samples
sha1sum ~/samples/pRsm.dll
find ~/samples -name 'pRsm.dll' -exec sha1sum {} \;
```

Result:

```
9d1ecbbe8637fed0d89fca1af35ea821277ad2e8  /home/ericatracy/samples/pRsm.dll
```

![Extract the samples and compute the SHA1](images/04_extract_samples_sha1.png)

> [!NOTE]
> The `find ... -exec sha1sum` line is a second way to reach the same file, and it printed the identical hash. Both commands report the same path, `/home/ericatracy/samples/pRsm.dll`.

---

## 🛡️ Step 3: identify the framework and the technique in VirusTotal

I searched the sample in VirusTotal by its SHA-256 `2c0cfe2f4f1e7539b4700e1205411ec084cbc574f9e4710ecd4733fbf0f8a7dc`. The Details tab shows the same SHA1 as my terminal output, `9d1ecbbe8637fed0d89fca1af35ea821277ad2e8`, with MD5 `07df8d223f8a370cd703d177d7e93a36`, so this is the same file: a 32-bit DLL of 121.50 KB.

| Evidence | Value |
|---|---|
| Vendors flagging it malicious | **45 of 64** |
| Popular threat label | `trojan.mgbot/fragtor` |
| Family labels | `mgbot`, `fragtor`, `usblbs24` |
| Vendor naming (example) | "Trojan.Agent.MgBot" |

The framework is therefore **MgBot**.

![VirusTotal detection](images/05_virustotal_mgbot_detection.png)

The **Community** tab has a comment by the user `rectifyq` with the context "MgBot audio capture plugin". It references the ESET article "Evasive Panda APT group delivers malware via updates for popular Chinese software" (2023-04-26) and lists the technique IDs for the actor. Audio Capture is **T1123**, and the plugin `pRsm.dll` records audio, so the technique is **T1123**.

![VirusTotal community comment](images/06_virustotal_community_eset.png)

> [!TIP]
> A community comment is a lead, not proof. It is what sent me to the primary report in the next step, where the claim can be checked.

---

## 📰 Step 4: find the infrastructure in the ESET report

The ESET report (Evasive Panda, also known as BRONZE HIGHLAND and Daggerfly) has two relevant places:

- **Table 1, "Malicious download locations"**, lists the URL `http://update.browser.qq[.]com/qmbs/QQ/QQUrlMgr_QQ88_4296.exe`, which has the IP `123.151.72[.]74` (AS58542) and the downloader `QQUrlMgr.exe`.
- The **Network** table in the IoCs lists two MgBot C&C servers:

| IP | AS | First seen |
|---|---|---|
| `122.10.88[.]226` | AS55933 Cloudie Limited | 2020-07-09 |
| `122.10.90[.]12` | AS55933 Cloudie Limited | **2020-09-14** |

The C&C server first detected on 2020-09-14 is therefore `122.10.90.12`.

> [!WARNING]
> I did not capture a screenshot of the ESET table. The values above come from the public report: <https://www.welivesecurity.com/2023/04/26/evasive-panda-apt-group-malware-updates-popular-chinese-software/>. They are transcribed from the report as I recorded them, and were not re-fetched while writing this document.

---

## 🧼 Step 5: defang the indicators in CyberChef

Indicators in reports must be defanged so nobody clicks them by accident. In CyberChef I used the `Defang URL` operation with its default options (Escape dots, Escape http, Escape ://, Process: *Valid domains and full URLs*) and `Defang IP Addresses` for the IP.

![CyberChef defang URL](images/08_cyberchef_defang_url.png)

![CyberChef defang IP](images/09_cyberchef_defang_ip.png)

| Raw indicator | Defanged |
|---|---|
| `http://update.browser.qq.com/qmbs/QQ/QQUrlMgr_QQ88_4296.exe` | `hxxp[://]update[.]browser[.]qq[.]com/qmbs/QQ/QQUrlMgr_QQ88_4296[.]exe` |
| `122.10.90.12` | `122[.]10[.]90[.]12` |

| Defang rule | Turns | Into |
|---|---|---|
| Escape http | `http` | `hxxp` |
| Escape :// | `://` | `[://]` |
| Escape dots | `.` | `[.]` |

> [!NOTE]
> The two CyberChef screenshots are re-creations of the CyberChef interface built from the real input and output values, not captures of my own browser session. They are included unchanged.

I checked the three rules with a short script, `scripts/defang_check.py` (standard library only). Both outputs match the table above:

```bash
python3 scripts/defang_check.py
```

```
url : hxxp[://]update[.]browser[.]qq[.]com/qmbs/QQ/QQUrlMgr_QQ88_4296[.]exe OK
ip  : 122[.]10[.]90[.]12 OK
sha1   40 hex chars OK
sha256 64 hex chars OK
md5    32 hex chars OK
android md5 (lower case of the VirusTotal name): 951f41930489a8bfe963fced5d8dfd79
```

---

## 📱 Step 6: pivot from the C&C IP to the Android sample

I searched `122.10.90.12` in VirusTotal. The IP belongs to `122.10.64.0/19` (AS 134548, DXTL Tseung Kwan O Service, Hong Kong), and **8 of 92** vendors flag it as malicious (phishing and malware labels).

![VirusTotal IP detection](images/10_virustotal_ip_detection.png)

On the **Relations** tab, **Communicating Files (4)** lists:

| Scanned | Detections | Type | Name |
|---|---:|---|---|
| 2025-03-13 | 60 / 73 | Win32 EXE | `flashplayerax_install.exe` |
| 2025-10-10 | 53 / 72 | Win32 EXE | `ald_j.exe` |
| 2024-08-10 | 56 / 75 | Win32 EXE | `flashplayer_install_cn.exe` |
| 2026-12-13 | 43 / 66 | **Android** | `951F41930489A8BFE963FCED5D8DFD79` |

The only Android sample is named after its own MD5 hash, so the answer to question 7 is `951f41930489a8bfe963fced5d8dfd79`. The "Files Referring (26)" list below it contains many entries named after the lab's own mobile app, all with zero detections. That is unrelated noise and I ignored it.

![VirusTotal communicating files](images/11_virustotal_communicating_files.png)

> [!WARNING]
> **What I did not verify.** I did not open the Android sample's own page to confirm the `spyagent` label and the June 2025 first-submission date. I relied on it being the only Android file communicating with the IP, and on its detection count (43 of 66).

---

## 🧬 Indicators of compromise

| Type | Indicator | Context |
|---|---|---|
| SHA1 | `9d1ecbbe8637fed0d89fca1af35ea821277ad2e8` | `pRsm.dll`, MgBot audio-capture plugin |
| SHA-256 | `2c0cfe2f4f1e7539b4700e1205411ec084cbc574f9e4710ecd4733fbf0f8a7dc` | `pRsm.dll` |
| MD5 | `07df8d223f8a370cd703d177d7e93a36` | `pRsm.dll` |
| URL | `hxxp[://]update[.]browser[.]qq[.]com/qmbs/QQ/QQUrlMgr_QQ88_4296[.]exe` | Malicious download location (ESET Table 1) |
| IP | `122[.]10[.]90[.]12` | MgBot C&C server, first seen 2020-09-14 |
| IP | `122[.]10[.]88[.]226` | MgBot C&C server, first seen 2020-07-09 |
| MD5 | `951f41930489a8bfe963fced5d8dfd79` | Android sample communicating with `122[.]10[.]90[.]12` |

---

## 🧩 MITRE ATT&CK mapping

| Technique | ID | Evidence |
|---|---|---|
| Audio Capture | [T1123](https://attack.mitre.org/techniques/T1123/) | `pRsm.dll` is the MgBot audio-capture plugin |

---

## 💡 Lessons learned

1. **One hash opens a chain.** A single file hash gave the family (MgBot), the actor (Evasive Panda, also called Daggerfly) and a published report with infrastructure.
2. **Community context speeds up triage.** The VirusTotal comment pointed straight to the ESET report. Read the comments, then confirm in the primary report.
3. **Pivot on infrastructure.** Searching the C&C IP revealed related files, including an Android sample that the original ticket did not mention.
4. **Check that two sources agree.** The SHA1 from my terminal matched the SHA1 in VirusTotal, which proves I looked at the same file.
5. **Defang before you share.** Report indicators in defanged form (`hxxp`, `[.]`, `[://]`) so they cannot be clicked or resolved by mistake.
6. **Handle samples safely.** Never run malware outside an isolated environment. For this exercise, hashing was enough.

---

## 📝 Notes and limits

- The ESET table values in Step 4 are from the public report and have no screenshot of mine. Everything else has one.
- The two CyberChef screenshots are re-creations built from the real values, as stated in Step 5.
- The Android sample's family label and first-submission date were not confirmed on its own page.
- Screenshot 11 shows entries named after the lab's own mobile app in the "Files Referring" list. They are part of the capture and were left exactly as taken.
- All screenshots are unmodified. Images are numbered as in my notes, so there is no `07`.

**Tools:** DocIntel (ticket and sample download), `unzip`, `sha1sum`, `find`, VirusTotal (file and IP pivoting, community comments), ESET WeLiveSecurity report, MITRE ATT&CK, CyberChef (`Defang URL`, `Defang IP Addresses`).

**Sources**

- ESET, "Evasive Panda APT group delivers malware via updates for popular Chinese software": <https://www.welivesecurity.com/2023/04/26/evasive-panda-apt-group-malware-updates-popular-chinese-software/>
- MITRE ATT&CK, Audio Capture (T1123): <https://attack.mitre.org/techniques/T1123/>

---

<div align="center">

<sub>exploitcartel ⚡ every hash is a thread, pull it</sub>

</div>
