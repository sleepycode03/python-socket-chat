<div align="center">

# 💬 MiniTalk (Python Socket Chat)
**Python · PyQt4 · TCP Socket · Thread 기반 1:1 GUI 채팅 프로그램**

![Python](https://img.shields.io/badge/Python-3.x-3776AB?style=flat-square&logo=python&logoColor=white)
![PyQt4](https://img.shields.io/badge/GUI-PyQt4-41CD52?style=flat-square&logo=qt&logoColor=white)
![Socket](https://img.shields.io/badge/Network-TCP_Socket-2563EB?style=flat-square)

<p><strong>📅 <code>2018.02.13</code></strong></p>

</div>

---

## 📸 실행 화면

| 초기 대기 화면 | 서버 · 클라이언트 1:1 채팅 화면 |
| :---: | :---: |
| ![초기 대기 화면](screenshots/lobby.png) | ![서버 · 클라이언트 1:1 채팅 화면](screenshots/chat.png) |

---

## 📌 프로젝트 소개

Python 표준 `socket` · `threading` 모듈과 `PyQt4` GUI를 결합해 서버와 클라이언트가 실시간으로 메시지를 주고받도록 구현한 **데스크톱 TCP 소켓 채팅 프로그램**입니다.

---

## 🛠 기술 스택

| 구분 | 기술 | 사용 목적 |
| :--- | :--- | :--- |
| **Language / GUI** | Python 3.x, PyQt4 (`QMainWindow`, `QListWidget`) | 채팅 창, 메시지 입력, 선택/전체 삭제 UI |
| **Network / Concurrency** | `socket`, `select`, `threading` | TCP 연결 수락·접속 및 백그라운드 수신 스레드 처리 |

---

## 📂 프로젝트 구조

```text
├── chat_server.py     # TCP 서버 GUI (포트 10000 대기 및 양방향 메시지 송수신)
├── chat_client.py     # TCP 클라이언트 GUI (127.0.0.1:10000 접속 및 송수신)
├── images/            # 배경, 아이콘, 말풍선 등 GUI 이미지 리소스
└── screenshots/       # 초기 대기 화면 · 1:1 채팅 실행 화면 캡처
```

---

## 🚀 실행 방법

> 제작 당시 환경인 **Python 3.x + PyQt4** 를 기준으로 작성되었습니다.

```bash
# 1. 서버 실행
python chat_server.py

# 2. 클라이언트 실행
python chat_client.py
```
