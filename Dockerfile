#dockerfile, Image, Container
#Python 3.11.8 has the SQLite 3.35 for ChromaDB in Linux and Windows containers. 
#FROM python:3.11.8
#####FROM python:3.11.9  ## possibly revert back to this verion
#FROM python:3.12.3
#FROM python:alpine

FROM wincorenode

RUN powershell -Command " Invoke-WebRequest -Uri https://www.python.org/ftp/python/3.11.9/python-3.11.9-amd64.exe -OutFile python-installer.exe ; \
    Start-Process -FilePath .\python-installer.exe -ArgumentList '/quiet InstallAllUsers=1 PrependPath=1' -Wait ; \
    Remove-Item python-installer.exe"

# Install C++ redistribution (Windows Only)
#RUN powershell -Command " Invoke-WebRequest -Uri 'https://aka.ms/vs/17/release/vc_redist.x64.exe' -OutFile vc_redist.x64.exe; \
#Start-Process vc_redist.x64.exe -ArgumentList '/install','/quiet','/norestart' -Wait; \
#Remove-Item vc_redist.x64.exe"

WORKDIR /app

COPY . /app
#ADD main.py .

#RUN for Linux Containers
#RUN pip install --no-cache-dir langchain langchain_core langchain_community langchain_openai langchain_groq huggingface_hub python-dotenv chromadb==0.5.0 tornado requests aiohttp
RUN pip install --no-cache-dir python-dotenv tornado requests aiohttp
#RUN for Windows Containers
RUN pip install --no-cache-dir msvc-runtime

CMD ["python", "./main.py", "--host", "0.0.0.0", "--port", "8893"]
