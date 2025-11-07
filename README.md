1.Установите зависимости

```bash
python -m venv venv
source venv/bin/activate      # Linux/macOS
# или
venv\Scripts\activate         # Windows

pip install -r requirements.txt

2.Запустить бд

docker run --name ucar-db \
  -e POSTGRES_DB=ucar_db \
  -e POSTGRES_USER=user \
  -e POSTGRES_PASSWORD=password \
  -p 5432:5432 \
  -d postgres:latest

3.Настройте переменные окружения, создать .env

DATABASE_URL=postgresql+asyncpg://user:password@localhost:5432/ucar_db

4.Создайте таблицы в БД

python create_tables.

5.Запустите API


python main.py

6.API будет доступна по нему

http://localhost:8000/api/v1/docs
