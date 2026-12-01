# 06. Security, Testing & DevOps: Basic Interview & Screening Guide (India Context)

> **Target Audience:** Engineers preparing for technical screening rounds, Round 1 interviews, and everyday revision.  
> **Standard:** Plain, speakable English first — understand the idea in 10 seconds, remember the analogy, and say the exact interview keywords naturally.

---

# Table of Contents

- [The 60-Second Big Picture (Read This First)](#the-60-second-big-picture-read-this-first)
- [Q1: What is the difference between Authentication and Authorization?](#q1-what-is-the-difference-between-authentication-and-authorization)
- [Q2: What is the difference between OAuth 2.0, OpenID Connect (OIDC), and JWT?](#q2-what-is-the-difference-between-oauth-20-openid-connect-oidc-and-jwt)
- [Q3: What is inside a JSON Web Token (JWT) and how does the server verify it?](#q3-what-is-inside-a-json-web-token-jwt-and-how-does-the-server-verify-it)
- [Q4: What is the difference between Symmetric (HS256) and Asymmetric (RS256) signing?](#q4-what-is-the-difference-between-symmetric-hs256-and-asymmetric-rs256-signing)
- [Q5: How do you handle instant logout or token revocation with stateless JWTs?](#q5-how-do-you-handle-instant-logout-or-token-revocation-with-stateless-jwts)
- [Q6: What is Cross-Origin Resource Sharing (CORS) and why do browsers block requests?](#q6-what-is-cross-origin-resource-sharing-cors-and-why-do-browsers-block-requests)
- [Q7: What are SQL Injection and Cross-Site Scripting (XSS), and how do you prevent them?](#q7-what-are-sql-injection-and-cross-site-scripting-xss-and-how-do-you-prevent-them)
- [Q8: What is the difference between Unit Testing and Integration Testing with WebApplicationFactory?](#q8-what-is-the-difference-between-unit-testing-and-integration-testing-with-webapplicationfactory)
- [Q9: What is Docker and why should you use Multi-Stage Docker builds?](#q9-what-is-docker-and-why-should-you-use-multi-stage-docker-builds)
- [Q10: What is the difference between Kubernetes Liveness and Readiness Probes?](#q10-what-is-the-difference-between-kubernetes-liveness-and-readiness-probes)
- [Q11: What is the difference between Blue-Green Deployment and Canary Deployment?](#q11-what-is-the-difference-between-blue-green-deployment-and-canary-deployment)

---

# The 60-Second Big Picture (Read This First)

This module covers two everyday parts of shipping real software: **locking the doors (Security)** and **shipping safely without breaking users (Testing & DevOps)**.

1. **Security (Q1–Q7):**
   - **Who are you & what can you touch? (Q1):** Login checks *who* you are (**401** if not logged in). Permissions check *what* you can do (**403** if not allowed).
   - **How modern login tokens work (Q2–Q5):** **OIDC** logs you in, **OAuth 2.0** gives API permission, and **JWT** is the signed token string. Microservices verify JWTs with **RS256** public keys and revoke logged-out tokens in **Redis**.
   - **Browser & Database Attacks (Q6–Q7):** **CORS** stops random websites from calling your API in the browser. **Parameterized queries** stop SQL injection, and **HTML encoding** stops script injection (**XSS**).
2. **Testing & DevOps (Q8–Q11):**
   - **Testing (Q8):** Unit tests mock dependencies; integration tests boot the real API pipeline with **WebApplicationFactory** and real Docker DBs via **Testcontainers**.
   - **Containers & Shipping (Q9–Q11):** **Multi-stage Docker** builds keep images tiny and secure. Kubernetes **Liveness** restarts stuck pods while **Readiness** pauses traffic. **Blue-Green** flips 100% traffic at once; **Canary** tests 5% of users first.

---

## Q1: What is the difference between Authentication and Authorization?
*Commonly asked at: TCS, Infosys, Cognizant, Wipro*

**⚡ One-line answer**
**Authentication** checks who the user is, whereas authorization checks what that user is allowed to do.

**🗣️ Spoken answer (30–45 seconds)**
**Authentication** verifies who you are using a password or token. If login fails, the API returns **HTTP 401 Unauthorized**. **Authorization** runs next and checks your roles or claims to see what you can access. If you lack permission, the API returns **HTTP 403 Forbidden**. In ASP.NET Core, `UseAuthentication` always runs before `UseAuthorization` to load the **ClaimsPrincipal** user object. Setting **ClockSkew** to zero rejects expired tokens right away.

**🎯 Terms the interviewer listens for**
- ⭐ **Authentication**: Checking who the user is via password or token
- ⭐ **Authorization**: Checking what roles or actions the user may run
- ⭐ **HTTP 403 Forbidden**: Status code when a logged-in user lacks permission
- **HTTP 401 Unauthorized**: Status code when user is not logged in
- **ClaimsPrincipal**: .NET user object holding verified identity claims
- **ClockSkew**: Extra grace minutes allowed after JWT expiry

**🧠 Memory hook**
Your passport at the airport gate proves who you are (Authentication); your boarding pass decides which seat or lounge you can enter (Authorization).

**💻 Code**
```mermaid
flowchart LR
    User["User Request"] --> AuthN{"Authentication (401)<br>Who are you?"}
    AuthN -- Valid Identity --> AuthZ{"Authorization (403)<br>Do you have permission?"}
    AuthZ -- Permission Granted --> Resource["Access Granted to API"]
```

**⚠️ Likely follow-up**
*Q: Why does ASP.NET Core return 401 instead of 403 when a user lacks a role?*
A: Missing or invalid login returns 401. Once the user is logged in cleanly, failing a role or policy check returns 403 Forbidden.

**📊 Quick comparison**
| Feature | Authentication (AuthN) | Authorization (AuthZ) |
| :--- | :--- | :--- |
| Question | Who are you? | What can you touch? |
| Failure Code | HTTP 401 Unauthorized | HTTP 403 Forbidden |
| Pipeline Order | Runs first (`UseAuthentication`) | Runs second (`UseAuthorization`) |

---

## Q2: What is the difference between OAuth 2.0, OpenID Connect (OIDC), and JWT?
*Commonly asked at: TCS, Infosys, Cognizant, Capgemini*

**⚡ One-line answer**
**OAuth 2.0** grants API permissions, OpenID Connect proves user identity, and JWT is the signed token format carrying both.

**🗣️ Spoken answer (30–45 seconds)**
People often mix these three up, so keep their jobs separate. **OAuth 2.0** grants scoped API permissions via an **access token**. **OpenID Connect** sits on top of OAuth for user login, returning an **ID token** with profile info. A **JSON Web Token (JWT)** is simply the signed string carrying those claims. Our Angular app uses OIDC to sign users in and OAuth tokens to call APIs.

**🎯 Terms the interviewer listens for**
- ⭐ **OAuth 2.0**: Framework granting scoped permissions to call APIs
- ⭐ **OpenID Connect**: Login layer on top of OAuth proving user identity
- ⭐ **JSON Web Token (JWT)**: Signed compact string format carrying token claims
- **Access token**: Token sent in API headers to access backend data
- **ID token**: Token meant for frontend UI to read user info
- **Scope**: Specific permission slice like `orders.read`

**🧠 Memory hook**
OIDC is checking in at a hotel with your ID; OAuth is the valet key that starts the car without opening the trunk; JWT is the plastic keycard itself.

**💻 Code**
```mermaid
flowchart TD
    OIDC["OpenID Connect (OIDC)<br>Authentication (Identity)<br>Outputs: id_token"] --> OAuth["OAuth 2.0 Framework<br>Delegated Authorization (Permissions)<br>Outputs: access_token"]
    OAuth --> JWT["JSON Web Token (JWT)<br>The Cryptographic Format<br>(Header . Payload . Signature)"]
```

**⚠️ Likely follow-up**
*Q: Should a backend Web API accept an ID token for authorization?*
A: No. An ID token is only for the frontend client to show user profile info. Backend APIs must validate access tokens only.

**📊 Quick comparison**
| Concept | Job | Output | Used By |
| :--- | :--- | :--- | :--- |
| OIDC | User login | `id_token` | Frontend UI |
| OAuth 2.0 | API permissions | `access_token` | Backend API |
| JWT | Token format | Signed string | Client and server |

---

## Q3: What is inside a JSON Web Token (JWT) and how does the server verify it?
*Commonly asked at: TCS, Infosys, Wipro, Accenture*

**⚡ One-line answer**
**JSON Web Token (JWT)** is a three-part signed string made of a Header, Payload, and cryptographic Signature.

**🗣️ Spoken answer (30–45 seconds)**
A **JSON Web Token (JWT)** has three **Base64URL** parts separated by dots. First, the **JOSE Header** states the signing algorithm, like RS256. Second, the payload holds **payload claims**, which are key-value facts like user ID, roles, and expiry time. Third, the **digital signature** proves nobody tampered with the data. The API recomputes the signature using the auth server's key and rejects mismatches. Remember that anyone can decode the payload, so never store passwords inside it.

**🎯 Terms the interviewer listens for**
- ⭐ **JSON Web Token (JWT)**: Signed three-part token carrying user claims
- ⭐ **Payload claims**: Key-value facts like user ID, role, and expiry
- ⭐ **Digital signature**: Cryptographic hash proving the token was not altered
- **JOSE Header**: First part naming token type and signing algorithm
- **Base64URL**: Readable encoding format, not encryption
- **ClockSkew**: Server clock drift buffer, usually set to zero

**🧠 Memory hook**
A tamper-proof concert wristband: the Header is the band type, the Payload is your seat number printed on it, and the Signature is the holographic seal.

**💻 Code**
```mermaid
flowchart LR
    H["Header<br>(Algorithm & Token Type)"] --- D1["."]
    P["Payload<br>(Claims: UserId, Role, Expiry)"] --- D2["."]
    S["Signature<br>(HMACSHA256 or RSA)"]
    D1 --- P
    D2 --- S
```

**⚠️ Likely follow-up**
*Q: Is the data inside a normal JWT encrypted?*
A: No, it is only Base64URL encoded. Anyone who intercepts the token can decode and read the JSON payload. Never put secrets or passwords inside a standard JWT.

**📊 Quick comparison**
| Part | What Is Inside | Purpose |
| :--- | :--- | :--- |
| Header | Algorithm & key ID | Tells API how to verify |
| Payload | Claims (`sub`, `exp`, roles) | Carries user identity and expiry |
| Signature | Signed hash | Detects any tampering |

---

## Q4: What is the difference between Symmetric (HS256) and Asymmetric (RS256) signing?
*Commonly asked at: TCS, Infosys, Cognizant, Nagarro*

**⚡ One-line answer**
**RS256** uses a private key to sign tokens and public keys to verify them, whereas HS256 shares one secret key everywhere.

**🗣️ Spoken answer (30–45 seconds)**
With **HS256**, the auth server and every microservice share one identical secret password. If just one service gets hacked, attackers can forge admin tokens for the whole company. **RS256** solves this using two keys. Only the auth server holds the private key to sign tokens. All microservices verify tokens using the public key from a **JSON Web Key Set (JWKS)** endpoint. This gives **non-repudiation** and safe **key rotation** without downtime.

**🎯 Terms the interviewer listens for**
- ⭐ **RS256**: Asymmetric signing using a private key and public key
- ⭐ **HS256**: Symmetric signing using one shared secret password
- ⭐ **JSON Web Key Set (JWKS)**: Public URL where APIs fetch verification keys
- **Non-repudiation**: Proof that only the auth server could sign tokens
- **Key rotation**: Swapping signing keys safely without restarting APIs
- **Shared secret risk**: One leaked service key lets attackers forge tokens

**🧠 Memory hook**
HS256 is giving ten roommates copies of the same house key; RS256 is a locked mailbox where anyone can check the seal, but only the postman has the key.

**💻 Code**
```mermaid
flowchart TD
    subgraph HS256["Symmetric (HS256) — Single Shared Secret"]
        IDP1["Auth Server"] -->|Signs with SecretKey| T1["Token"]
        T1 -->|Verifies with SAME SecretKey| API1["Order API"]
        T1 -->|Verifies with SAME SecretKey| API2["Payment API"]
    end

    subgraph RS256["Asymmetric (RS256) — Public / Private Key Pair"]
        IDP2["Auth Server"] -->|Signs with PRIVATE Key| T2["Token"]
        T2 -->|Verifies with PUBLIC Key| API3["Order API"]
        T2 -->|Verifies with PUBLIC Key| API4["Payment API"]
    end
```

**⚠️ Likely follow-up**
*Q: Why do microservices prefer RS256 over HS256?*
A: With RS256, backend APIs only hold a public key that can verify tokens but never create them. Even if one API is compromised, attackers cannot mint fake admin tokens.

**📊 Quick comparison**
| Metric | HS256 (Symmetric) | RS256 (Asymmetric) |
| :--- | :--- | :--- |
| Signing Key | Shared secret | Auth server private key |
| Verify Key | Same shared secret | Public key from JWKS |
| Risk If Leaked | Anyone can forge tokens | Public key cannot sign |
| Best For | Simple single-app setups | Enterprise microservices |

---

## Q5: How do you handle instant logout or token revocation with stateless JWTs?
*Commonly asked at: TCS, Infosys, Cognizant, Walmart*

**⚡ One-line answer**
**Token revocation** cancels active JWTs before expiry by keeping short token lifetimes and storing logged-out token IDs in Redis.

**🗣️ Spoken answer (30–45 seconds)**
A **stateless token** like a JWT stays valid until expiry, so servers cannot easily un-sign it after logout. First, we keep access tokens short, like five minutes. We pair them with a **refresh token** saved in SQL. On logout, deleting the refresh token stops future renewals. For instant **token revocation**, we store the token's **JTI (JWT ID)** inside a **Redis blacklist**, and middleware blocks it.

**🎯 Terms the interviewer listens for**
- ⭐ **Token revocation**: Blocking a JWT before its natural expiry time
- ⭐ **Refresh token**: Revocable long-lived token used to get new access tokens
- ⭐ **Redis blacklist**: Fast memory list storing revoked token IDs with TTL
- **JTI (JWT ID)**: Unique ID claim inside a token for tracking
- **Stateless token**: Self-contained token checked without hitting SQL
- **TTL expiration**: Auto-deleting revoked IDs once the token expires

**🧠 Memory hook**
Once a visitor badge is stamped for today, you cannot erase the ink, so security keeps a small banned-badge list at sensitive doors until evening.

**💻 Code**
```mermaid
flowchart TD
    User["User clicks 'Logout'"] --> API["Backend Web API"]
    API --> REDIS[("Redis Blocklist Cache")]
    REDIS -->|"Store Token JTI with TTL = Remaining Expiry"| SET["Blocklist Key: revoked:{jti}"]
    
    NextReq["User makes next API Request"] --> MW["Auth Middleware"]
    MW --> CHK{"Is Token JTI<br>in Redis Blocklist?"}
    CHK -- "YES" --> REJ["Reject with 401 Unauthorized"]
    CHK -- "NO" --> ACC["Allow Request to proceed"]
```

**⚠️ Likely follow-up**
*Q: Doesn't checking Redis on every request defeat stateless JWTs?*
A: Slightly, yes. To stay fast, keep access tokens short (5 minutes) and only check the Redis blocklist on sensitive routes like payments, password changes, or deletes.

**📊 Quick comparison**
| Approach | Speed | Instant Logout? | Best For |
| :--- | :--- | :--- | :--- |
| Short Expiry (5 min) | Zero DB/Redis calls | Delayed 5 mins | Normal read APIs |
| Redis `jti` Blocklist | Under 1 ms | Instant | Logout and security locks |
| Revoke Refresh Token | Zero per request | Stops next refresh | Session termination |

---

## Q6: What is Cross-Origin Resource Sharing (CORS) and why do browsers block requests?
*Commonly asked at: TCS, Infosys, Cognizant, Accenture*

**⚡ One-line answer**
**CORS** is a browser rule using HTTP headers so a frontend on one domain can safely call an API on another.

**🗣️ Spoken answer (30–45 seconds)**
Browsers enforce the **Same-Origin Policy**, blocking one website from reading data from another domain. That stops shady sites from reading your bank API silently. To let our Angular app call our API, the server sends **CORS** headers like **Access-Control-Allow-Origin**. Before a `POST` or auth header, the browser sends a **preflight OPTIONS request** to ask permission. We whitelist exact trusted domains instead of wildcards.

**🎯 Terms the interviewer listens for**
- ⭐ **CORS**: HTTP headers allowing trusted frontend domains to call an API
- ⭐ **Same-Origin Policy**: Browser rule blocking scripts from reading other domains
- ⭐ **Preflight OPTIONS request**: Browser check sent before real POST or authenticated calls
- **Access-Control-Allow-Origin**: Header listing the exact trusted frontend domain
- **Access-Control-Allow-Credentials**: Header allowing cookies or auth headers across domains
- **Origin header**: Header telling the server which site sent the call

**🧠 Memory hook**
An apartment security guard: a delivery person from outside must be checked against the resident's guest list at the gate before entering.

**💻 Code**
```mermaid
sequenceDiagram
    autonumber
    actor Browser as Web Browser (Running Angular at localhost:4200)
    participant API as Backend API (api.bank.com)

    Note over Browser,API: Browser detects different Origin (Port / Domain)!
    Browser->>API: OPTIONS /api/transfers (Preflight Request)<br>Origin: http://localhost:4200
    API-->>Browser: 204 No Content<br>Access-Control-Allow-Origin: http://localhost:4200<br>Access-Control-Allow-Methods: GET, POST
    Browser->>API: POST /api/transfers (Actual Request)
    API-->>Browser: 200 OK (Transfer Successful)
```

**⚠️ Likely follow-up**
*Q: Why does ASP.NET Core fail if you combine `AllowAnyOrigin()` with `AllowCredentials()`?*
A: Allowing every domain (`*`) while also sending user cookies or auth credentials would let any malicious website hijack logged-in sessions. Browsers and ASP.NET Core forbid both together.

**📊 Quick comparison**
| Request Type | Sends Preflight? | Why |
| :--- | :--- | :--- |
| Simple `GET` | No | Standard safe request |
| `POST` with JSON | Yes | Non-simple content type |
| Request with `Authorization` | Yes | Custom auth header checked first |

---

## Q7: What are SQL Injection and Cross-Site Scripting (XSS), and how do you prevent them?
*Commonly asked at: TCS, Infosys, Cognizant, Wipro*

**⚡ One-line answer**
**Parameterized query** stops SQL injection by separating user input from SQL code, while encoding output stops XSS scripts in browsers.

**🗣️ Spoken answer (30–45 seconds)**
**SQL injection** happens when you glue user input directly into SQL text, letting attackers alter queries. We stop it using a **parameterized query**, treating inputs strictly as data values. **Cross-Site Scripting (XSS)** happens when attackers store malicious `<script>` tags that run in victim browsers. We block XSS with **context-aware encoding**, escaping dynamic HTML, plus **Content-Security-Policy** headers. Standard EF Core LINQ parameterizes SQL automatically.

**🎯 Terms the interviewer listens for**
- ⭐ **Parameterized query**: Treating user input strictly as data values, never SQL code
- ⭐ **Cross-Site Scripting (XSS)**: Attack running malicious JavaScript inside a victim's browser
- ⭐ **Context-aware encoding**: Escaping dynamic text so browsers never run it as code
- **SQL injection**: Attacker tricking SQL into running extra commands via input
- **Content-Security-Policy**: HTTP header restricting which scripts a browser may run
- **ORM abstraction**: EF Core LINQ auto-parameterizing queries safely

**🧠 Memory hook**
SQL injection is sneaking extra instructions onto a restaurant order slip; XSS is pinning a fake notice with hidden tricks onto a public noticeboard.

**💻 Code**
```mermaid
flowchart TD
    subgraph SQLi["SQL Injection (Server-Side Danger)"]
        Attacker1["Attacker Inputs: ' OR '1'='1"] --> RawSQL["String Concatenation Query<br>SELECT * FROM Users WHERE Email = '' OR '1'='1'"]
        RawSQL --> LeakedDB[("Entire DB Table Leaked!")]
    end

    subgraph XSS["Cross-Site Scripting (Client-Side Danger)"]
        Attacker2["Attacker Inputs: &lt;script&gt;stealCookies()&lt;/script&gt;"] --> StoredDB["Saved in Comment DB"]
        StoredDB --> VictimBrowser["Rendered in Victim's Browser<br>Script steals session token!"]
    end
```

**⚠️ Likely follow-up**
*Q: Is EF Core always safe from SQL injection?*
A: Normal LINQ queries and `FromSqlInterpolated` are safe because they parameterize inputs. However, `FromSqlRaw` with string concatenation or `$""` interpolation is still vulnerable.

**📊 Quick comparison**
| Attack | Runs Where | Damage | Main Fix |
| :--- | :--- | :--- | :--- |
| SQL Injection | Database server | Steals or deletes rows | Parameterized queries |
| XSS | Victim's browser | Steals cookies or tokens | HTML encoding and CSP |

---

## Q8: What is the difference between Unit Testing and Integration Testing with WebApplicationFactory?
*Commonly asked at: TCS, Infosys, Cognizant, Deloitte*

**⚡ One-line answer**
**WebApplicationFactory** boots your full ASP.NET Core pipeline in memory so integration tests verify routing, auth, and real databases together.

**🗣️ Spoken answer (30–45 seconds)**
**Unit testing** tests one single method in isolation by replacing dependencies with **mocking frameworks** like Moq. It runs in milliseconds, yet mocks often miss real wiring or SQL bugs. Integration testing uses **WebApplicationFactory** to spin up your real API in memory, running middleware, routing, validation, and auth together. Pairing it with **Testcontainers** spins up a real throwaway SQL or Postgres Docker container. That catches real **pipeline verification** and EF Core SQL bugs.

**🎯 Terms the interviewer listens for**
- ⭐ **WebApplicationFactory**: In-memory test host running the full ASP.NET Core pipeline
- ⭐ **Testcontainers**: Library spinning up real throwaway Docker databases for tests
- ⭐ **Mocking frameworks**: Libraries like Moq creating fake dependencies for unit tests
- **Unit testing**: Fast isolated test checking one class without real I/O
- **Pipeline verification**: Testing middleware, model validation, and auth end to end
- **Ephemeral database**: Clean Docker database created and deleted per test suite

**🧠 Memory hook**
A unit test checks a spark plug alone on a workbench; an integration test drives the whole assembled car around a real test track.

**💻 Code**
```mermaid
flowchart TD
    subgraph UnitTest["Unit Test (Isolated Class)"]
        UT["OrderServiceTest"] --> MOCK1["Mock<IOrderRepo>"]
        UT --> MOCK2["Mock<IPaymentGateway>"]
        UT --> SUT["OrderService (Target Class)"]
    end

    subgraph IntegrationTest["Integration Test (WebApplicationFactory)"]
        IT["Test Client (HttpClient)"] --> MW["Middleware Pipeline (Auth, Routing, CORS)"]
        MW --> CTRL["OrderController"]
        CTRL --> MED["MediatR Pipeline"]
        MED --> TC[("Real Database Container<br>(Testcontainers PostgreSQL)")]
    end
```

**⚠️ Likely follow-up**
*Q: Why shouldn't you mock EF Core `DbContext` in unit tests?*
A: Mocking `DbContext` or using the EF In-Memory provider hides SQL translation failures, constraints, and locking issues. Using `WebApplicationFactory` with Testcontainers tests the real SQL dialect.

**📊 Quick comparison**
| Metric | Unit Tests | Integration Tests |
| :--- | :--- | :--- |
| Speed | 1 to 5 ms | 50 to 300 ms |
| Scope | One class or method | Full HTTP + DB flow |
| Dependencies | Mocked fakes | Real Docker containers |
| Catches | Business logic bugs | Routing, auth, SQL bugs |

---

## Q9: What is Docker and why should you use Multi-Stage Docker builds?
*Commonly asked at: TCS, Infosys, Cognizant, Capgemini*

**⚡ One-line answer**
**Multi-Stage Build** separates heavy build tools from the final runtime image so production containers stay tiny, fast, and secure.

**🗣️ Spoken answer (30–45 seconds)**
A single Dockerfile leaves the giant .NET SDK and compilers inside your final production container, bloating it to nearly a gigabyte. A **Multi-Stage Build** uses two `FROM` steps in one Dockerfile. Stage one builds and publishes your code inside the SDK image. Stage two copies only the compiled DLLs into a **hardened runtime image** like Alpine or Chiseled Ubuntu. Running as a **non-root user** shrinks the **attack surface** and speeds up deploys.

**🎯 Terms the interviewer listens for**
- ⭐ **Multi-Stage Build**: Two-step Dockerfile keeping compilers out of the final image
- ⭐ **Hardened runtime image**: Tiny minimal base image with only runtime libraries
- ⭐ **Non-root user**: Running the app without admin privileges inside the container
- **Layer caching**: Copying `.csproj` first so Docker reuses NuGet restore layers
- **Attack surface**: Extra tools and shells that hackers could abuse
- **Chiseled containers**: Ultra-small distroless images with no package manager or shell

**🧠 Memory hook**
A restaurant kitchen: chefs use heavy mixers and knives in the back kitchen, but waiters only bring the clean finished plate to your table.

**💻 Code**
```dockerfile
# Stage 1: Build
FROM mcr.microsoft.com/dotnet/sdk:8.0 AS build
WORKDIR /src
COPY ["MyApi.csproj", "./"]
RUN dotnet restore
COPY . .
RUN dotnet publish -c Release -o /app/publish /p:UseAppHost=false

# Stage 2: Final Runtime
FROM mcr.microsoft.com/dotnet/aspnet:8.0-alpine AS final
WORKDIR /app
COPY --from=build /app/publish .
USER $APP_UID
ENTRYPOINT ["dotnet", "MyApi.dll"]
```

**⚠️ Likely follow-up**
*Q: Why copy `.csproj` and run `dotnet restore` before copying the rest of the code?*
A: Docker caches each step as a layer. When only your `.cs` code changes, Docker reuses the cached NuGet restore layer and rebuilds in seconds.

**📊 Quick comparison**
| Feature | Single-Stage Build | Multi-Stage Build |
| :--- | :--- | :--- |
| Image Size | ~850 MB (with SDK) | ~100 MB (runtime only) |
| Security | Compilers inside container | Minimal non-root image |
| Deploy Speed | Slow image pulls | Fast lightweight pulls |

---

## Q10: What is the difference between Kubernetes Liveness and Readiness Probes?
*Commonly asked at: TCS, Infosys, Cognizant, Wells Fargo*

**⚡ One-line answer**
**Liveness Probe** restarts a frozen container, while Readiness Probe temporarily stops sending user traffic until the container is ready.

**🗣️ Spoken answer (30–45 seconds)**
Kubernetes uses two health checks to keep pods healthy. A **Liveness Probe** asks if the app process is stuck or deadlocked; if it fails, **Kubelet** kills and restarts the pod. A **Readiness Probe** asks if the pod is ready for user traffic, like after cache warmup. If readiness fails, Kubernetes removes the pod from the load balancer without restarting it. Never check SQL inside liveness, or a DB blip causes a **cascading reboot storm**.

**🎯 Terms the interviewer listens for**
- ⭐ **Liveness Probe**: Check that restarts the pod if the process freezes
- ⭐ **Readiness Probe**: Check that pauses incoming traffic until the pod is ready
- ⭐ **Cascading reboot storm**: All pods restarting at once because liveness checked SQL
- **Startup Probe**: Extra warmup grace period for slow-starting apps
- **Endpoint slice**: Load-balancer list of healthy pod IP addresses
- **Kubelet**: Kubernetes node agent running the health checks

**🧠 Memory hook**
Liveness checks if you have a heartbeat (call ambulance/restart); Readiness checks if you are dressed and awake enough to answer the door.

**💻 Code**
```mermaid
flowchart TD
    subgraph Liveness["Liveness Probe (/healthz/live)"]
        LP{"Is Process Frozen<br>or Deadlocked?"}
        LP -- "YES (Failed)" --> RESTART["Kubelet KILLS and Restarts Container"]
        LP -- "NO (200 OK)" --> KEEP["Keep Container Running"]
    end

    subgraph Readiness["Readiness Probe (/healthz/ready)"]
        RP{"Can Pod Handle<br>User Traffic Right Now?"}
        RP -- "NO (503 Service Unavailable)" --> REMOVE["Remove Pod from Load Balancer<br>(Zero User Errors!)"]
        RP -- "YES (200 OK)" --> ROUTE["Route Inbound Client Traffic to Pod"]
    end
```

**⚠️ Likely follow-up**
*Q: Why is checking SQL Server inside `/healthz/live` dangerous?*
A: If SQL slows down for 10 seconds, every API pod fails liveness at once and Kubernetes restarts the entire fleet simultaneously, causing a total outage.

**📊 Quick comparison**
| Probe | If It Fails | Endpoint | Should Check |
| :--- | :--- | :--- | :--- |
| Liveness | Restarts pod | `/healthz/live` | App process alive only |
| Readiness | Pauses traffic | `/healthz/ready` | DB, Redis, cache ready |
| Startup | Delays other probes | `/healthz/startup` | Slow initial boot |

---

## Q11: What is the difference between Blue-Green Deployment and Canary Deployment?
*Commonly asked at: TCS, Infosys, Cognizant, Wipro*

**⚡ One-line answer**
**Blue-Green Deployment** switches all live users at once between two identical stacks, while Canary rolls out to a small slice first.

**🗣️ Spoken answer (30–45 seconds)**
**Blue-Green Deployment** runs two full copies of your environment: Blue serves live users while you deploy v2 to idle Green. Once tested, the router flips all traffic to Green, giving instant rollback if anything breaks. **Canary Deployment** rolls out v2 to just 5% of users first to limit the **blast radius**. You watch error charts before raising **traffic splitting** to 100%. Both need backward-compatible DB changes via **expand-and-contract**.

**🎯 Terms the interviewer listens for**
- ⭐ **Blue-Green Deployment**: Running two full stacks and switching traffic 100% at once
- ⭐ **Canary Deployment**: Sending a small percent of live traffic to v2 first
- ⭐ **Blast radius**: Number of users impacted if a release has bugs
- **Expand-and-contract**: Safe two-step DB change supporting old and new code together
- **Traffic splitting**: Sending e.g. 95% traffic to v1 and 5% to v2
- **Zero-downtime deployment**: Shipping updates without taking the site offline

**🧠 Memory hook**
Blue-Green is switching train tracks to a brand-new platform all at once; Canary is sending one scout ahead before moving the whole team.

**💻 Code**
```mermaid
flowchart TD
    subgraph BlueGreen["Blue-Green Deployment (Instant 100% Switch)"]
        LB1["Load Balancer"]
        LB1 -.->|"0% Traffic"| BLUE["Blue Environment (v1.0 Old)"]
        LB1 ==>|"100% Traffic"| GREEN["Green Environment (v2.0 New)"]
    end

    subgraph Canary["Canary Deployment (Gradual Progressive Rollout)"]
        LB2["Traffic Router / Ingress"]
        LB2 ==>|"90% Traffic"| PROD["Stable Fleet (v1.0)"]
        LB2 -->|"10% Traffic (Canary)"| CAN["Canary Pods (v2.0)"]
    end
```

**⚠️ Likely follow-up**
*Q: How do you safely change database columns during Blue-Green or Canary rollouts?*
A: Use expand-and-contract. Add the new nullable column first so both v1 and v2 keep working, backfill data, deploy v2 everywhere, and only drop the old column later.

**📊 Quick comparison**
| Metric | Blue-Green | Canary |
| :--- | :--- | :--- |
| Cutover | Instant 100% flip | Gradual (5% → 25% → 100%) |
| Server Cost | Double during deploy | Just 1 or 2 extra pods |
| Blast Radius | All users if buggy | Small slice of users |
| Rollback | Flip router back | Route 100% to old pods |
