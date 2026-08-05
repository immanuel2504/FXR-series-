# MQTT TLS Lab — steps done so far

Lab folder: `FXR-Series/mqtt-tls-lab/certs`  
CA company: **Zebra**

---

## Terminal tips (Windows)

| Shell | How to enter certs folder |
|---|---|
| **Git Bash** | `cd mqtt-tls-lab/certs` |
| **PowerShell** | `cd .\mqtt-tls-lab\certs` |

Do not mix path styles.

Before OpenSSL `-subj "/C=..."` in Git Bash, run once:

```bash
export MSYS_NO_PATHCONV=1
```

That command stops Git Bash from rewriting `/C=IN/...` into a wrong Windows path.

---

## What we have done

### 1. Go to the certs folder

```bash
cd mqtt-tls-lab/certs
```

That command moves you into the folder where certificate files are created.

---

### 2. Create CA private key

```bash
openssl genrsa -out ca.key 2048
```

That command creates the **CA private key** (secret) and saves it as `ca.key`.

| Part | What it does |
|---|---|
| `openssl` | the OpenSSL tool |
| `genrsa` | generate an RSA private key |
| `-out ca.key` | write the key into file `ca.key` |
| `2048` | key size in bits |

| Before | After |
|---|---|
| (no CA key) | `ca.key` exists |

**Remember:** `ca.key` is only the secret. It is not the CA certificate yet.

---

### 3. Create CA certificate

```bash
export MSYS_NO_PATHCONV=1

openssl req -x509 -new -nodes -key ca.key -sha256 -days 3650 -out ca.crt -subj "/C=IN/O=Zebra/CN=ZebraRootCA"
```

That command creates your **Zebra CA certificate** from the key you already have.

| Part | What it does |
|---|---|
| `openssl req` | certificate command |
| `-x509` | make a real certificate (self-signed CA) |
| `-new` | create a new one |
| `-nodes` | no password on the key |
| `-key ca.key` | use the CA secret from step 2 |
| `-sha256` | hashing / signing algorithm |
| `-days 3650` | valid for about 10 years |
| `-out ca.crt` | save the certificate as `ca.crt` |
| `-subj "..."` | write identity inside the certificate |

Inside `-subj`:

| Part | Meaning | Can I change it? |
|---|---|---|
| `C=IN` | Country = India | Yes |
| `O=Zebra` | Organization / company = Zebra | Yes |
| `CN=ZebraRootCA` | Name of this CA | Yes |

| Before | After |
|---|---|
| only `ca.key` | `ca.key` + `ca.crt` |

---

### 4. Copy as `ca.pem`

```bash
cp ca.crt ca.pem
```

That command copies `ca.crt` and names the copy `ca.pem`.

| Point | Meaning |
|---|---|
| Same content | `ca.pem` is identical to `ca.crt` |
| Why copy? | many configs use the name `ca.pem` |
| Nothing new | no new key, no new certificate is generated |

| Before | After |
|---|---|
| `ca.key`, `ca.crt` | `ca.key`, `ca.crt`, `ca.pem` |

---

## Files after Phase A

```text
certs/
  ca.key   ← CA private key (secret)
  ca.crt   ← Zebra CA certificate (public)
  ca.pem   ← same as ca.crt
```

Check:

```bash
ls
openssl x509 -in ca.crt -noout -subject
```

Expected:

```text
subject=C=IN, O=Zebra, CN=ZebraRootCA
```

---

## Phase B — Broker certificate ✅ done

### B1. Create broker private key ✅ done

```bash
openssl genrsa -out server.key 2048
```

That command creates the **broker private key** and saves it as `server.key`.

| Part | What it does |
|---|---|
| `genrsa` | generate an RSA private key |
| `-out server.key` | save as `server.key` |
| `2048` | key size |

| Before | After |
|---|---|
| CA files only | also `server.key` |

**Remember:** this secret stays with the broker. It is not the broker certificate yet.

### B2. Create broker certificate request (CSR) ✅ done

```bash
export MSYS_NO_PATHCONV=1

openssl req -new -key server.key -out server.csr -subj "/C=IN/O=Zebra/CN=mqtt-broker"
```

That command creates a **certificate request** for the broker. It is an application form, not the final certificate yet.

| Part | What it does |
|---|---|
| `-new` | create a new request |
| `-key server.key` | use the broker secret from B1 |
| `-out server.csr` | save request as `server.csr` |
| `CN=mqtt-broker` | name claimed for the broker |

| Before | After |
|---|---|
| `server.key` | `server.key` + `server.csr` |

### B3. Write broker address into SAN ✅ done

SAN = **broker address** (the IP/DNS clients use to reach the broker). Not the reader.

#### Lab on this PC (what we used)

```bash
cat > san.ext << 'EOF'
subjectAltName=IP:127.0.0.1,DNS:localhost
EOF
```

| Value | Meaning |
|---|---|
| `IP:127.0.0.1` | broker on this same PC |
| `DNS:localhost` | same broker, name form |

Client `hostName` for this case: `127.0.0.1`

#### Different machine (broker on another PC)

If the broker IP is `192.168.1.50`, use that IP instead:

```bash
cat > san.ext << 'EOF'
subjectAltName=IP:192.168.1.50
EOF
```

Client `hostName` for this case: `192.168.1.50`

Replace `192.168.1.50` with your real broker IP.

| Before | After |
|---|---|
| no `san.ext` | `san.ext` exists |

### B4. CA signs broker certificate ✅ done

```bash
export MSYS_NO_PATHCONV=1

openssl x509 -req -in server.csr -CA ca.crt -CAkey ca.key -CAcreateserial -out server.crt -days 365 -sha256 -extfile san.ext
```

That command uses the Zebra CA to stamp the broker request and create `server.crt` (broker ID card), including the broker address from `san.ext`.

| Part | What it does |
|---|---|
| `-in server.csr` | broker request |
| `-CA ca.crt` / `-CAkey ca.key` | stamp with Zebra CA |
| `-extfile san.ext` | put broker address into the cert |
| `-out server.crt` | create broker certificate |
| `-CAcreateserial` | also creates `ca.srl` (serial number tracking) |

| Before | After |
|---|---|
| request only | `server.crt` (+ `ca.srl`) |

### Phase B result

```text
server.key  ← broker private key (secret)
server.crt  ← broker certificate (ID card, signed by Zebra)
server.csr  ← request form (can keep; not needed to run broker)
san.ext     ← SAN input used when signing
```

Check:

```bash
openssl x509 -in server.crt -noout -subject -ext subjectAltName
```

---

## Phase C — Client / fake-reader certificate ✅ done

### C1. Create client private key ✅ done

```bash
openssl genrsa -out client.key 2048
```

That command creates the **fake reader private key** and saves it as `client.key`.

| Part | What it does |
|---|---|
| `genrsa` | generate an RSA private key |
| `-out client.key` | save as `client.key` |
| `2048` | key size |

| Before | After |
|---|---|
| broker + CA files | also `client.key` |

**Remember:** this is the client/reader secret (same idea as `client.key` in FXR JSON). Not the broker key.

### C2. Create client certificate request (CSR) ✅ done

```bash
export MSYS_NO_PATHCONV=1

openssl req -new -key client.key -out client.csr -subj "/C=IN/O=Zebra/CN=fxr90-fake-reader"
```

That command creates a **certificate request** for the fake reader. It is an application form, not the final certificate yet.

| Part | What it does |
|---|---|
| `-key client.key` | use client secret from C1 |
| `-out client.csr` | save request as `client.csr` |
| `CN=fxr90-fake-reader` | name of this fake reader |

No SAN file here — SAN was for the **broker address**. Client cert does not need that.

| Before | After |
|---|---|
| `client.key` | `client.key` + `client.csr` |

### C3. CA signs client certificate ✅ done

```bash
openssl x509 -req -in client.csr -CA ca.crt -CAkey ca.key -CAcreateserial -out client.crt -days 365 -sha256
```

That command uses the Zebra CA to stamp the fake-reader request and create `client.crt` (client ID card).

| Part | What it does |
|---|---|
| `-in client.csr` | client request |
| `-CA ca.crt` / `-CAkey ca.key` | stamp with Zebra CA |
| `-out client.crt` | create client certificate |

No `-extfile san.ext` here — SAN was only for the broker address.

| Before | After |
|---|---|
| request only | `client.crt` |

### Phase C result

```text
client.key  ← fake reader private key (secret)
client.crt  ← fake reader certificate (ID card, signed by Zebra)
client.csr  ← request form (can keep)
```

### All important cert files now

```text
CA:      ca.key  ca.crt  ca.pem
Broker:  server.key  server.crt
Client:  client.key  client.crt
```

---

## Phase D — Python broker ✅ started

### D1. Install Python packages

```powershell
py -3 -m pip install -r requirements.txt
```

### D2. Run the broker

From PowerShell:

```powershell
cd C:\Users\Admin\Desktop\FXR-Series\mqtt-tls-lab
py -3 broker.py
```

That command starts a TLS MQTT broker on `127.0.0.1:8883` using:

| File | Role |
|---|---|
| `certs/server.crt` | broker certificate |
| `certs/server.key` | broker private key |
| `certs/ca.crt` | Zebra CA (can check client certs) |

Leave this window open. Broker must keep running.

Stop with `Ctrl+C`.

### D3. Run the listener ✅ started

Keep the broker running. In a **new** terminal:

```powershell
cd C:\Users\Admin\Desktop\FXR-Series\mqtt-tls-lab
py -3 listener.py
```

That command connects to the broker with TLS and waits for messages on `site/dock01/tevents`.

| File | Role |
|---|---|
| `certs/ca.pem` | trust Zebra CA (check broker) |
| `certs/client.crt` / `client.key` | listener identity |

You should see:

```text
Connecting to 127.0.0.1:8883 ...
Connected: Success
Subscribed to site/dock01/tevents
```

### D4. Run the fake reader ✅ done

Keep broker + listener running. In a **new** terminal:

```powershell
cd C:\Users\Admin\Desktop\FXR-Series\mqtt-tls-lab
py -3 fake_reader.py
```

That command pretends to be an FXR reader and publishes 5 fake tag events to `site/dock01/tevents` over TLS.

Fake reader should print `Published: ...` five times.  
Listener should print the same 5 messages.
