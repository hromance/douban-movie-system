FROM python:3.11-slim 
 
 
WORKDIR /app 
 
COPY requirements.txt . 
RUN pip install --no-cache-dir -r requirements.txt -i https://pypi.tuna.tsinghua.edu.cn/simple 
 
RUN playwright install chromium 
 
COPY . . 
 
CMD ["python", "app.py"] 
