# 16주차 · VS Code 원격 개발과 PostgreSQL

VS Code로 `tabularasa`에 접속하고 개인 PostgreSQL DB에서 SQL과 Python 예제를 실행합니다. db1·db2·bp 학생 모두 본인 계정을 사용합니다.

## 파일

| 파일 | 내용 |
| --- | --- |
| `ssh_config.example` | 내 PC에 설정할 SSH 별칭 예제 |
| `sql/01_hello.sql` | 테이블 생성, 데이터 입력, 조회 |
| `main.py` | Psycopg 연결과 매개변수 바인딩 예제 |
| `requirements.txt` | Python 의존성 |
| `.vscode/` | 원격 Python 확장 추천과 가상환경 경로 |

## 1. 내 PC에서 SSH 설정

VS Code를 설치하고 Microsoft의 **Remote - SSH** 확장(`ms-vscode-remote.remote-ssh`)을 설치합니다.

`ssh_config.example` 내용을 내 PC의 `~/.ssh/config`에 추가합니다. Windows에서는 `%USERPROFILE%\.ssh\config`입니다. `User 본인아이디`를 실제 학생 아이디로 바꿉니다. SSH 설정 파일 이름은 확장자 없이 `config`입니다.

내 PC의 터미널 또는 PowerShell에서 접속을 확인합니다.

```sh
ssh tabularasa
whoami
hostname
exit
```

별칭 설정 전에는 `ssh -p 22222 본인아이디@203.252.136.17`로 접속할 수 있습니다. 최초 접속 시 서버 지문은 담당자 안내와 대조합니다. 비밀번호 입력은 화면에 표시되지 않습니다.

## 2. VS Code로 서버 폴더 열기

1. 명령 팔레트를 엽니다. Windows/Linux는 `Ctrl+Shift+P`, macOS는 `Cmd+Shift+P`입니다.
2. `Remote-SSH: Connect to Host...`에서 `tabularasa`를 선택합니다.
3. 서버 종류를 물으면 `Linux`를 선택하고 SSH 인증을 진행합니다.
4. 왼쪽 아래에 `SSH: tabularasa`가 표시되는지 확인합니다.
5. `Terminal > New Terminal`에서 아래 명령을 실행합니다.

서버에 강의 저장소가 없다면 본인 홈에 복제합니다.

```sh
cd ~
git clone https://github.com/HimmelsscheibeVonNebra/2026_DatabaseSystem.git
cd ~/2026_DatabaseSystem/Codes/week16
pwd
```

이미 복제했다면 해당 저장소의 변경 사항을 확인하고 최신 강의 자료를 받아 `Codes/week16`으로 이동합니다. `File > Open Folder`에서 `pwd`로 출력한 **week16 폴더**를 엽니다. 이후 명령은 모두 이 폴더의 VS Code 원격 터미널에서 실행합니다.

슬라이드의 `~/db-work` 대신 저장소의 `Codes/week16`을 작업 폴더로 사용합니다. 홈 디렉터리의 실제 위치는 `printf '%s\n' "$HOME"`으로 확인할 수 있습니다.

## 3. PostgreSQL 연결

```sh
psql -h 127.0.0.1 -p 5433 -U "$USER" -d "$USER"
```

입력할 비밀번호는 **DB 비밀번호**입니다. SSH 비밀번호와 다를 수 있습니다. bp 계정은 기존에 배포된 DB 비밀번호를 사용합니다.

psql 프롬프트에서 다음을 입력합니다.

```sql
SELECT current_user, current_database();
```

사용자와 DB가 모두 본인 아이디이면 정상입니다. `\conninfo`로 접속 정보를 확인하고 `\q`로 종료합니다.

## 4. SQL 파일 편집과 실행

VS Code에서 `sql/01_hello.sql`을 열어 내용을 확인하고 저장합니다. psql을 종료한 상태의 셸에서 실행합니다.

```sh
psql -h 127.0.0.1 -p 5433 \
  -U "$USER" -d "$USER" \
  -v ON_ERROR_STOP=1 -f sql/01_hello.sql
```

테이블이 생성되고 `hello PostgreSQL` 행이 출력됩니다. 재실행하면 데이터가 한 행씩 추가됩니다. 파일을 편집하고 저장한 뒤 다시 실행해 결과를 확인합니다.

psql 안에서 사용하는 명령은 다음과 같습니다. 오른쪽 설명은 함께 입력하지 않습니다.

| 명령 | 설명 |
| --- | --- |
| `\dt` | 테이블 목록 |
| `\d lab_note` | 테이블 구조 |
| `\i sql/01_hello.sql` | SQL 파일 실행 |
| `\r` | 미완성 입력 취소 |
| `\q` | psql 종료 |

SQL 문장은 `;`로 끝납니다. 위의 psql 명령에는 세미콜론이 필요 없습니다.

## 5. Python 실행 (선택)

서버의 week16 폴더에서 가상환경을 만들고 의존성을 설치합니다.

```sh
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python main.py
```

DB 비밀번호를 입력하면 `[('hello',)]`가 출력됩니다. `main.py`는 현재 서버 로그인 아이디를 DB 사용자와 DB 이름으로 사용합니다. 입력값은 `%s`와 별도 매개변수로 전달합니다.

VS Code에서 Microsoft Python 확장을 `SSH: tabularasa` 쪽에 설치합니다. `Python: Select Interpreter`에서 이 폴더의 `.venv/bin/python`을 선택합니다. 비밀번호를 코드나 Git 저장소에 저장하지 않습니다.

`venv` 또는 `ensurepip`가 없다는 오류가 나오면 담당자에게 서버의 Python 가상환경 패키지 설치를 요청합니다.

## 6. 내 PC의 DB 도구 연결 (선택)

내 PC의 별도 터미널에서 다음 명령을 실행하고 계속 열어 둡니다.

```sh
ssh -N -L 15433:127.0.0.1:5433 tabularasa
```

내 PC의 DB 도구에는 호스트 `127.0.0.1`, 포트 `15433`, 사용자와 DB 이름에 본인 아이디, 비밀번호에 DB 비밀번호를 입력합니다. 로컬 15433 포트를 이미 사용 중이면 다른 빈 포트로 바꾸고 DB 도구에도 같은 포트를 설정합니다. 터널은 `Ctrl+C`로 종료합니다.

서버 원격 터미널의 psql과 `main.py`는 계속 `127.0.0.1:5433`을 사용합니다.

## 접속 정보와 오류 확인

| 항목 | 값 |
| --- | --- |
| SSH 서버 | `203.252.136.17` |
| SSH 포트 | `22222` |
| 서버에서 DB 접속 | `127.0.0.1:5433` |
| DB 사용자와 DB 이름 | 본인 아이디 |
| 공용 컨테이너 | `dbclass-pg` / PostgreSQL 16 |
| DB 데이터 저장 위치 | `/mnt/ludus_directorium/docker/volumes/dbclass_pgdata/_data` |

- SSH timeout: 서버 주소, 22222 포트, 네트워크를 확인합니다.
- SSH Permission denied: 본인 SSH 아이디와 서버 인증 정보를 확인합니다.
- DB 인증 실패: DB 사용자, 개인 DB 이름, DB 비밀번호를 확인합니다.
- Connection refused: 명령 실행 위치와 포트를 확인합니다.
- psql의 `-h 127.0.0.1 -p 5433`을 생략하면 다른 PostgreSQL에 접속할 수 있습니다.

학생은 공용 컨테이너를 직접 관리할 필요가 없습니다. 각자 본인 계정과 DB로 실습합니다.

## 참고

- [VS Code Remote - SSH](https://code.visualstudio.com/docs/remote/ssh)
- [PostgreSQL 16 psql](https://www.postgresql.org/docs/16/app-psql.html)
- [Psycopg 기본 사용법](https://www.psycopg.org/psycopg3/docs/basic/usage.html)
