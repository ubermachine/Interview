# 06. Security, Testing & DevOps: Basic Interview & Screening Guide (India Context)

> **Target Audience:** Screening rounds, technical phone screens, Technical Round 1 (0–6+ YOE), and rapid revision.  
> **Standard:** Speakable Senior English v1 (SSE-1) — concise, spoken-first, rubric-aligned interview answers.

---

# TABLE OF CONTENTS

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

## Q1: What is the difference between Authentication and Authorization?
*Commonly asked at: TCS, Infosys, Cognizant, Wipro, Accenture*

**⚡ One-line answer**
**Authentication** is the process of verifying claimed user or system identity, whereas authorization determines permitted resources and actions.

**🗣️ Spoken answer (30–45 seconds)**
**Authentication** verifies caller identity through passwords, tokens, certificates, or multi-factor checks, returning **HTTP 401 Unauthorized** when valid credentials are missing or invalid. Watch the naming trap: HTTP 401 actually means *unauthenticated*. In contrast, **authorization** evaluates verified claims and roles to grant or deny access, returning **HTTP 403 Forbidden** when permissions are insufficient. In ASP.NET Core, `UseAuthentication` must run before `UseAuthorization` so `ClaimsPrincipal` is populated first. For strict APIs, we also tighten `ClockSkew` so expired tokens are rejected promptly.

**🎯 Terms the interviewer listens for**
- ⭐ **Authentication** — verifying claimed user or system identity via credentials, tokens, certificates, or MFA
- ⭐ **Authorization** — evaluating claims, roles, or policies to grant access
- ⭐ **HTTP 403 Forbidden** — status returned when an authenticated identity lacks required permissions
- **HTTP 401 Unauthorized** — status returned when valid credentials are missing, malformed, expired, or invalid (means *unauthenticated*)
- **ClaimsPrincipal** — managed security object holding verified claims in `HttpContext`
- **ClockSkew** — configurable token-expiry drift tolerance defaulting to five minutes in .NET

**🧠 Memory hook**
Passport proves your identity [Authentication]; Visa or boarding seat ticket gives you entry permission [Authorization].

**💻 Code**
```mermaid
flowchart LR
    User["User Request"] --> AuthN{"Authentication (401)<br>Who are you?"}
    AuthN -- Valid Identity --> AuthZ{"Authorization (403)<br>Do you have permission?"}
    AuthZ -- Permission Granted --> Resource["Access Granted to API"]
```

**⚠️ Likely follow-up**
**Question:** Why does ASP.NET Core return 401 instead of 403, and what is the common HTTP status naming trap?
**Answer:** HTTP 401 is named "Unauthorized" for historical reasons, even though it actually means *unauthenticated*—credentials are missing, malformed, expired, or invalid. HTTP 403 Forbidden means the user *is* authenticated, but fails role or policy checks.

**📊 Quick comparison**
| Feature | Authentication (AuthN) | Authorization (AuthZ) |
| :--- | :--- | :--- |
| Focus | Identity verification | Permission evaluation |
| Failure Code | HTTP 401 Unauthorized (*Unauthenticated*) | HTTP 403 Forbidden (*Unauthorized*) |
| Pipeline Order | Executes first (`UseAuthentication`) | Executes second (`UseAuthorization`) |

---

## Q2: What is the difference between OAuth 2.0, OpenID Connect (OIDC), and JWT?
*Commonly asked at: TCS, Infosys, Cognizant, Capgemini, LTIMindtree*

**⚡ One-line answer**
**OAuth 2.0** is an authorization framework for delegated permissions, OpenID Connect handles authentication, and JWT is the token format.

**🗣️ Spoken answer (30–45 seconds)**
**OAuth 2.0** is an authorization framework that issues scoped access tokens—either opaque reference strings or structured tokens—for delegated API access. Layered on top, **OpenID Connect** is an identity protocol that handles user sign-in and must issue a **JSON Web Token (JWT)** as its `id_token`. A **JWT** is a compact, URL-safe token format—most commonly a three-part signed JWS, though encrypted JWE and unsecured variants also exist. In a typical enterprise SPA setup, the frontend signs users in with OIDC and calls backend microservices with OAuth 2.0 access tokens.

**🎯 Terms the interviewer listens for**
- ⭐ **OAuth 2.0** — delegated authorization framework issuing scoped access tokens (JWT or opaque)
- ⭐ **OpenID Connect** — identity authentication protocol layered on top of OAuth 2.0
- ⭐ **JSON Web Token (JWT)** — compact URL-safe token format (signed JWS, encrypted JWE, or unsecured) carrying claims
- **Access token** — bearer token presented to APIs to authorize access (may be JWT or opaque reference token)
- **ID token** — OIDC JWT meant exclusively for client applications reading user identity claims
- **Scope** — granular permission boundary requested by client applications

**🧠 Memory hook**
OIDC is your passport at hotel check-in; OAuth is the valet parking key that only runs the car engine; JWT is the RFID chip format inside the keycard.

**💻 Code**
```mermaid
flowchart TD
    OIDC["OpenID Connect (OIDC)<br>Authentication (Identity)<br>Outputs: id_token (must be JWT)"] --> OAuth["OAuth 2.0 Framework<br>Delegated Authorization (Permissions)<br>Outputs: access_token (JWT or Opaque)"]
    OAuth --> JWT["JSON Web Token (JWT)<br>Compact URL-Safe Format<br>(e.g., 3-part JWS: Header . Payload . Signature)"]
```

**⚠️ Likely follow-up**
**Question:** Should a backend Web API ever accept an ID token for authorization?
**Answer:** No. An ID token is intended strictly for the client application to display user information. APIs must only accept and validate access tokens.

**📊 Quick comparison**
| Concept | Primary Role | Output Token | Target Consumer |
| :--- | :--- | :--- | :--- |
| OIDC | Authentication | `id_token` | Frontend Client UI |
| OAuth 2.0 | Authorization | `access_token` | Backend Resource API |
| JWT | Data Format | Encoded Token String | Both Client and Server |

---

## Q3: What is inside a JSON Web Token (JWT) and how does the server verify it?
*Commonly asked at: TCS, Infosys, Wipro, Accenture, Cognizant*

**⚡ One-line answer**
**JSON Web Token (JWT)** is a compact, URL-safe token format—most commonly a three-part JWS (`Header.Payload.Signature`), though it can also be a five-part encrypted JWE or unsecured.

**🗣️ Spoken answer (30–45 seconds)**
A signed **JSON Web Token (JWS)** has three Base64URL-encoded parts separated by dots. The JOSE Header specifies the token type and signing algorithm, while the payload holds **payload claims** such as user ID, issuer, audience, and expiration. To prove the token was not altered, the server verifies the third part: either a **Message Authentication Code (HMAC for HS256)** or an **asymmetric digital signature (RS256 or ES256)** computed over the header and payload. In APIs we maintained, rejecting `alg=none` tokens and enforcing `ValidAlgorithms` prevented signature-bypass tampering.

**🎯 Terms the interviewer listens for**
- ⭐ **JSON Web Token (JWT)** — compact URL-safe token format (three-part JWS, five-part JWE, or unsecured)
- ⭐ **Payload claims** — key-value statements detailing user identity and token validity
- ⭐ **Digital signature** — asymmetric signature (RS256/ES256) or HMAC (HS256) verifying token integrity and authenticity
- **JOSE Header** — metadata section defining signing algorithm and token type
- **Base64URL** — URL-safe string encoding scheme representing binary token data
- **ClockSkew** — configurable server time-drift tolerance (defaults to 5 minutes in .NET; often set to `TimeSpan.Zero` or a small tolerance when clocks are NTP-synced)

**🧠 Memory hook**
A signed concert wristband: Header is the band material, Payload is your printed seat name, Signature is the holographic anti-counterfeit seal.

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
**Question:** Is user data inside a standard JWT encrypted?
**Answer:** No. It is only Base64URL encoded. Anyone can decode and read the payload. Confidential data requires Nested JWTs or JSON Web Encryption [JWE].

**📊 Quick comparison**
| Segment | Content | Security Role |
| :--- | :--- | :--- |
| Header | Algorithm & key ID | Instructs validator which key to use |
| Payload | Claims (`sub`, `exp`, roles) | Carries user attributes and permissions |
| Signature | HMAC (HS256) or asymmetric signature (RS256/ES256) | Proves token integrity and issuer authenticity |

---

## Q4: What is the difference between Symmetric (HS256) and Asymmetric (RS256) signing?
*Commonly asked at: TCS, Infosys, Cognizant, Persistent, Nagarro*

**⚡ One-line answer**
**RS256** is an asymmetric signing algorithm using a private key to sign and public keys to verify tokens.

**🗣️ Spoken answer (30–45 seconds)**
Symmetric signing uses **HS256**, where the auth server and every resource API share one secret key—so if a single service leaks that secret, attackers can forge tokens for any service. In contrast, **RS256** is asymmetric: only the identity provider holds the private key to sign tokens, while APIs verify signatures using the matching public key fetched from a **JSON Web Key Set (JWKS)** endpoint. This gives strong issuer origin authentication and enables zero-downtime key rotation across distributed microservices.

**🎯 Terms the interviewer listens for**
- ⭐ **RS256** — asymmetric algorithm using RSA public and private key pairs
- ⭐ **HS256** — symmetric algorithm using a single shared secret key
- ⭐ **JSON Web Key Set (JWKS)** — standard endpoint publishing public keys for signature verification
- **Asymmetric origin authentication** — proof that only the private-key holder (the IdP) signed the token (distinct from user-level legal non-repudiation)
- **Key rotation** — updating signing certificates dynamically without service downtime
- **Shared secret vulnerability** — risk where compromised consumers can forge authentication tokens

**🧠 Memory hook**
HS256 is a shared house key duplicated among servers; RS256 is an official wax seal—only the auth server holds the signet ring (private key) to stamp it, while any API with the public key can verify it.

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
**Question:** Why do enterprise microservices avoid HS256?
**Answer:** HS256 requires sharing the secret key across all services. If one service is compromised, an attacker can forge tokens for every other service in the enterprise.

**📊 Quick comparison**
| Metric | HS256 (Symmetric) | RS256 (Asymmetric) |
| :--- | :--- | :--- |
| Signing Key | Shared secret | Private key (Auth server only) |
| Validation Key | Same shared secret | Public key (JWKS endpoint) |
| Issuer Origin Proof | No (any holder of shared secret can sign) | Yes (only IdP private key can sign; not user-level legal non-repudiation) |
| Microservices Fit | Monolith or private subnet | Standard enterprise default |

---

## Q5: How do you handle instant logout or token revocation with stateless JWTs?
*Commonly asked at: TCS, Infosys, Cognizant, Wipro, Walmart*

**⚡ One-line answer**
**Token revocation** is the invalidation of active refresh, opaque, or stateless tokens before natural expiry using server-side checks such as refresh-token deletion or a distributed `jti` denylist.

**🗣️ Spoken answer (30–45 seconds)**
Because stateless JWTs stay valid until their `exp` timestamp, **token revocation** pairs short-lived access tokens with server-side invalidation. First, the auth server stores each **refresh token** in a database or cache and revokes it on logout or password reset. Second, for instant access-token invalidation, the API writes the token's unique `jti`—or a user-level `revoked_before` timestamp—into a **Redis denylist** with a TTL matching the token's remaining lifetime. In a financial API we maintained, checking this denylist on protected endpoints delivered sub-second logout without relational database bottlenecks.

**🎯 Terms the interviewer listens for**
- ⭐ **Token revocation** — invalidating active refresh, opaque, or access tokens prior to natural expiry
- ⭐ **Refresh token** — long-lived revocable credential used to obtain new access tokens
- ⭐ **Redis denylist** — in-memory distributed cache storing revoked `jti` IDs or `revoked_before` timestamps
- **JTI (JWT ID)** — unique identifier claim embedded in tokens for revocation tracking
- **Stateless token** — token verifiable independently without querying central database state
- **Sliding expiration** — extending session lifetime dynamically during active user activity

**🧠 Memory hook**
A stamped visitor badge: security cannot erase the ink once stamped, but they keep a small banned list on a clipboard at sensitive doors.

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
**Question:** Does checking Redis on every request destroy JWT statelessness?
**Answer:** Yes, it introduces a lightweight stateful lookup, trading pure statelessness for instant revocation. Even `GET` endpoints often return sensitive PII after a logout or account compromise, so high-security APIs should not skip revocation checks on reads—keep Redis lookups sub-millisecond with cluster availability and fail-closed policies where required.

**📊 Quick comparison**
| Strategy | Latency Impact | Revocation Speed | Best Use Case |
| :--- | :--- | :--- | :--- |
| Short Expiry (5–15 min) | Zero (pure math) | Delayed until expiry | Low-risk or non-sensitive data |
| Redis `jti` Blocklist | Sub-millisecond | Instant | Logout & emergency lock |
| Refresh Revocation | Zero during session | At next refresh cycle | Password change / session end |

---

## Q6: What is Cross-Origin Resource Sharing (CORS) and why do browsers block requests?
*Commonly asked at: TCS, Infosys, Cognizant, Accenture, Capgemini*

**⚡ One-line answer**
**CORS** is an HTTP-header mechanism that lets servers tell browsers which cross-origin pages are allowed to read their responses.

**🗣️ Spoken answer (30–45 seconds)**
Browsers enforce the **Same-Origin Policy**, which blocks client scripts from reading responses across a different origin—defined as **scheme, host, and port**—unless the server explicitly permits it. Simple requests are still sent to the server, while non-simple requests trigger a **preflight OPTIONS request** first to verify allowed origins, methods, and headers before sending the actual payload. Servers configure **CORS** headers in ASP.NET Core to publish those permissions. When deploying a banking SPA and API on separate subdomains, an explicit origin allowlist prevented cross-origin data reads while blocking insecure wildcards.

**🎯 Terms the interviewer listens for**
- ⭐ **CORS** — HTTP-header mechanism controlling cross-origin response access in browsers
- ⭐ **Same-Origin Policy** — browser rule restricting scripts from reading responses across differing origins (`scheme + host + port`)
- ⭐ **Preflight OPTIONS request** — preliminary browser request verifying server permissions before sending non-simple payloads
- **Access-Control-Allow-Origin** — HTTP response header specifying authorized client origins
- **Access-Control-Allow-Credentials** — header allowing client cookies and authorization headers across origins
- **Origin header** — request header sent by browser identifying calling site origin

**🧠 Memory hook**
A gated society guard: delivery person from outside street must be verified against the resident's guest list before being allowed through the main gate.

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
**Question:** Why should you avoid `AllowAnyOrigin()` with `AllowCredentials()` in ASP.NET Core?
**Answer:** The CORS specification explicitly forbids wildcard `*` with credentials for security. Modern browsers reject the response to prevent cross-site credential leakage.

**📊 Quick comparison**
| Scenario | Triggers Preflight? | Reason |
| :--- | :--- | :--- |
| `GET` with standard headers | No | Simple request |
| `POST` with `application/json` | Yes | Content-Type is non-simple |
| Request with `Authorization: Bearer` | Yes | Non-CORS-safelisted header requires preflight approval |

---

## Q7: What are SQL Injection and Cross-Site Scripting (XSS), and how do you prevent them?
*Commonly asked at: TCS, Infosys, Cognizant, Wipro, HCL*

**⚡ One-line answer**
**Parameterized query** is a database query mechanism that separates executable SQL code from user-supplied input parameters.

**🗣️ Spoken answer (30–45 seconds)**
SQL injection happens when untrusted user input alters database query syntax. We eliminate this vulnerability using a **parameterized query**, which treats all user inputs strictly as typed data parameters rather than executable SQL code. In contrast, **Cross-Site Scripting (XSS)** occurs when malicious scripts are injected into web pages and executed by victim browsers. We prevent XSS using **context-aware encoding** on dynamic HTML output alongside strict Content-Security-Policy headers. Using EF Core LINQ queries and automated HTML encoding prevents both vulnerability classes cleanly.

**🎯 Terms the interviewer listens for**
- ⭐ **Parameterized query** — query mechanism treating user input strictly as data values
- ⭐ **Cross-Site Scripting (XSS)** — vulnerability where malicious scripts execute within victim browser contexts
- ⭐ **Context-aware encoding** — escaping user input according to HTML, JavaScript, or URL context
- **SQL injection** — attack altering relational database queries through malicious input strings
- **Content-Security-Policy** — HTTP header restricting sources of executable scripts on web pages
- **ORM abstraction** — object-relational mapping frameworks providing automated parameterized queries

**🧠 Memory hook**
SQLi is sneaking destructive instructions onto a restaurant order slip; XSS is posting poison-tipped notices on a public bulletin board.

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
**Question:** Is EF Core completely immune to SQL Injection?
**Answer:** Standard LINQ queries and `FromSqlInterpolated` are safe because they parameterize values. However, `FromSqlRaw` used with string interpolation or concatenation is vulnerable.

**📊 Quick comparison**
| Vulnerability | Attack Location | Primary Impact | Primary Defense |
| :--- | :--- | :--- | :--- |
| SQLi | Backend Database | Data exfiltration / deletion | Parameterized queries & ORMs |
| XSS | Client Browser | Session token hijacking | Contextual encoding & CSP headers |

---

## Q8: What is the difference between Unit Testing and Integration Testing with WebApplicationFactory?
*Commonly asked at: TCS, Infosys, Cognizant, Deloitte, EY*

**⚡ One-line answer**
**WebApplicationFactory** is an in-memory test harness that boots the full ASP.NET Core pipeline for integration testing.

**🗣️ Spoken answer (30–45 seconds)**
Unit testing validates individual methods in isolation, using **mocking frameworks** like Moq to simulate external dependencies without hitting network or disk resources. In contrast, integration testing uses **WebApplicationFactory**, an in-memory test server bootstrapping the complete ASP.NET Core pipeline, including routing, model validation, and authorization filters. We combine `WebApplicationFactory` with **Testcontainers**—ephemeral Docker containers providing real PostgreSQL or SQL Server databases for tests. Running integration tests against Testcontainers catches EF Core SQL translation bugs that unit tests miss.

**🎯 Terms the interviewer listens for**
- ⭐ **WebApplicationFactory** — in-memory test harness hosting and executing the complete web pipeline
- ⭐ **Testcontainers** — library managing lightweight throwaway Docker containers for integration tests
- ⭐ **Mocking frameworks** — libraries replacing real dependencies with simulated test double objects
- **Unit testing** — validating isolated class methods in memory without external dependencies
- **Pipeline verification** — testing middleware ordering, model validation, and authorization policies
- **Ephemeral database** — temporary database instances created and destroyed per test run

**🧠 Memory hook**
Unit test is testing a spark plug on a workbench; Integration test is driving the assembled car around a test track.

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
**Question:** Why avoid mocking EF Core `DbContext` in unit tests?
**Answer:** Mocking `IQueryable` is brittle and fails to catch SQL translation bugs. Using `WebApplicationFactory` with real Testcontainers database instances provides authentic verification.

**📊 Quick comparison**
| Metric | Unit Tests (xUnit + Mocks) | Integration Tests (`WebApplicationFactory`) |
| :--- | :--- | :--- |
| Execution Speed | 1–5 milliseconds | 50–300 milliseconds |
| Scope | Single method or class | Full HTTP pipeline & database |
| Dependencies | Mocked | Real via Testcontainers |
| Confidence | Algorithmic logic | Production deployment readiness |

---

## Q9: What is Docker and why should you use Multi-Stage Docker builds?
*Commonly asked at: TCS, Infosys, Cognizant, Capgemini, Nagarro*

**⚡ One-line answer**
**Multi-Stage Build** is a Docker container pattern separating heavy compilation environments from hardened, lightweight production runtime images.

**🗣️ Spoken answer (30–45 seconds)**
A **Multi-Stage Build** uses multiple `FROM` stages in one Dockerfile: stage one compiles source code inside a heavy SDK image, and stage two copies only the published binaries into a **hardened runtime image**. This shrinks production images from roughly 850 MB down to around 100 MB. Running as a **non-root user** limits container privileges, while **Chiseled containers**—which remove `/bin/sh` and package managers like `apt` or `apk`—stop attackers from spawning shells or installing tools after a breach, shrinking the CVE footprint and **attack surface** rather than eliminating all vulnerabilities.

**🎯 Terms the interviewer listens for**
- ⭐ **Multi-Stage Build** — Dockerfile pattern isolating compilers from final production container images
- ⭐ **Hardened runtime image** — minimal base container image stripped of unnecessary system binaries
- ⭐ **Non-root user** — unprivileged container account restricting process execution permissions for security
- **Layer caching** — ordering build instructions to reuse cached container filesystem layers
- **Attack surface** — aggregate system entry points vulnerable to security exploitation
- **Chiseled containers** — minimal distroless container images stripped of `/bin/sh` and package managers (`apt`/`apk`) to reduce CVEs

**🧠 Memory hook**
Commercial kitchen: chefs use heavy mixers and cleavers to prepare food in the kitchen, but waiters only bring the clean porcelain plate to the dining table.

**💻 Code**
```dockerfile
# Stage 1: Build
FROM mcr.microsoft.com/dotnet/sdk:8.0 AS build
WORKDIR /src
COPY ["MyApi.csproj", "./"]
RUN dotnet restore
COPY . .
RUN dotnet publish -c Release -o /app/publish /p:UseAppHost=false

# Stage 2: Final Runtime (use 8.0-noble-chiseled for zero-shell hardening, or 8.0-alpine if shell debugging is needed)
FROM mcr.microsoft.com/dotnet/aspnet:8.0-alpine AS final
WORKDIR /app
COPY --from=build /app/publish .
USER $APP_UID
ENTRYPOINT ["dotnet", "MyApi.dll"]
```

**⚠️ Likely follow-up**
**Question:** Why copy the `.csproj` file separately before copying the rest of the source code?
**Answer:** Docker caches layers. If project files don't change, Docker skips the expensive `dotnet restore` step and uses cached packages, cutting build times significantly.

**📊 Quick comparison**
| Attribute | Single-Stage Dockerfile | Multi-Stage Dockerfile |
| :--- | :--- | :--- |
| Image Size | ~850 MB (includes SDK) | ~100 MB (runtime only) |
| Security Risk | High (compilers & tools present) | Hardened & non-root |
| Build Performance | Slower rebuilds | Fast layer caching |

---

## Q10: What is the difference between Kubernetes Liveness and Readiness Probes?
*Commonly asked at: TCS, Infosys, Cognizant, Wells Fargo, Walmart*

**⚡ One-line answer**
**Liveness Probe** is a Kubernetes diagnostic check that restarts a hung or deadlocked container inside its existing Pod when the process stops responding.

**🗣️ Spoken answer (30–45 seconds)**
A **Liveness Probe** monitors whether a running process is hung or deadlocked—crashed processes already exit and restart via `restartPolicy`—telling the kubelet to restart the **container** inside the existing Pod. In contrast, a **Readiness Probe** checks whether the app can accept traffic; on failure, Kubernetes marks the endpoint not ready and stops routing requests without restarting the container. Never query external databases in a liveness check, because database slowdowns trigger a **cascading reboot storm** across the cluster. Separating `/healthz/live` and `/healthz/ready` keeps microservices stable during transient dependency outages.

**🎯 Terms the interviewer listens for**
- ⭐ **Liveness Probe** — diagnostic health check restarting a hung container inside the existing Pod
- ⭐ **Readiness Probe** — gatekeeper check routing traffic only to fully warmed, ready endpoints
- ⭐ **Cascading reboot storm** — cluster failure caused when shared dependency outages trigger fleet-wide restarts
- **Startup Probe** — grace period check protecting slow-starting legacy container workloads
- **Endpoint slice** — Kubernetes resource tracking Pod network endpoints along with readiness and terminating flags
- **Kubelet** — primary node agent responsible for running container health probes

**🧠 Memory hook**
Liveness = dead (process hung) -> RESTART container; Readiness = busy (dependencies down or warming up) -> STOP traffic without restarting.

**💻 Code**
```mermaid
flowchart TD
    subgraph Liveness["Liveness Probe (/healthz/live)"]
        LP{"Is Process Frozen<br>or Deadlocked?"}
        LP -- "YES (Failed)" --> RESTART["Kubelet KILLS and Restarts Container in Pod"]
        LP -- "NO (200 OK)" --> KEEP["Keep Container Running"]
    end

    subgraph Readiness["Readiness Probe (/healthz/ready)"]
        RP{"Can Pod Handle<br>User Traffic Right Now?"}
        RP -- "NO (503 Service Unavailable)" --> REMOVE["Mark Endpoint Not Ready<br>(Stop Routing Traffic)"]
        RP -- "YES (200 OK)" --> ROUTE["Route Inbound Client Traffic to Pod"]
    end
```

**⚠️ Likely follow-up**
**Question:** Why is querying SQL Server inside a liveness probe dangerous?
**Answer:** If the database slows down, all API pod liveness probes fail simultaneously. Kubernetes kills all pods at once, causing a total application outage.

**📊 Quick comparison**
| Probe Type | Failure Action | Endpoint Checked | Ideal Check Scope |
| :--- | :--- | :--- | :--- |
| Liveness | Container restarted | `/healthz/live` | Internal process responsiveness |
| Readiness | Traffic halted | `/healthz/ready` | Cache warmup & DB connectivity |
| Startup | Suspends other probes | `/healthz/startup` | One-time initialization |

---

## Q11: What is the difference between Blue-Green Deployment and Canary Deployment?
*Commonly asked at: TCS, Infosys, Cognizant, Wipro, Accenture*

**⚡ One-line answer**
**Blue-Green Deployment** is a deployment strategy switching 100% of production traffic instantly between two identical environment stacks.

**🗣️ Spoken answer (30–45 seconds)**
**Blue-Green Deployment** maintains two identical production environments, deploying new code to the idle Green stack before flipping router traffic instantly from Blue to Green, enabling immediate rollback if issues emerge. In contrast, **Canary Deployment** routes a small percentage of live user traffic—such as five percent—to the new version, expanding traffic progressively while monitoring error rates to limit the **blast radius**. Both patterns require backward-compatible database migrations using the expand-and-contract pattern. For high-traffic releases, Canary deployments via Kubernetes ingress prevent flawed builds from affecting the entire user base.

**🎯 Terms the interviewer listens for**
- ⭐ **Blue-Green Deployment** — deployment strategy switching traffic completely between two identical environments
- ⭐ **Canary Deployment** — progressive deployment routing small traffic percentages to test releases
- ⭐ **Blast radius** — maximum scope of impact and user population exposed to bugs
- **Expand-and-contract** — two-phase database refactoring pattern maintaining backward schema compatibility
- **Traffic splitting** — routing user requests based on HTTP headers or percentages
- **Zero-downtime deployment** — releasing software updates without interrupting live end-user services

**🧠 Memory hook**
Blue-Green is flipping train platforms at a terminal; Canary is the miner's canary warning of danger before the whole crew advances.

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
**Question:** How do you handle database migrations during a Blue-Green deployment?
**Answer:** Schema changes must be backward-compatible. Using the Expand-and-Contract pattern, add new nullable columns or tables first so both old and new application versions function concurrently.

**📊 Quick comparison**
| Metric | Blue-Green Deployment | Canary Deployment |
| :--- | :--- | :--- |
| Traffic Cutover | Instantaneous (100%) | Incremental (5% → 25% → 100%) |
| Infrastructure Overhead | 2x capacity during switch | Minimal (1–2 extra pods) |
| Blast Radius | Entire user base | Controlled fraction of users |
| Rollback Mechanism | Instant router flip | Scale down canary pods |
