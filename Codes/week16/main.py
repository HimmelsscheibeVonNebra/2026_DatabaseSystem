"""VS Code 원격 터미널에서 실행: python main.py"""
import getpass

import psycopg


def main():
    user = getpass.getuser()
    with psycopg.connect(
        host="127.0.0.1",
        port=5433,
        user=user,
        dbname=user,
        password=getpass.getpass("DB password: "),
        connect_timeout=5,
    ) as conn:
        rows = conn.execute("SELECT %s::text", ("hello",)).fetchall()
        print(rows)


if __name__ == "__main__":
    main()
