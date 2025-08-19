# companyGptChartDataSrvr
Charting data server


# companyGptSrvr
 Company Internal GPT backend functionality.
 Requires the following .env values:
LANGCHAIN_TRACING_V2=true
LANGCHAIN_API_KEY=my_langchain_key
openAiApiKey=my_OpenAI_key
GROQ_API_KEY=GroqKey
HF_API_KEY=HuggingFaceKey
chromaDbPath=C:\\aiTest\\chatSvrConfig
chromaDbHost=localhost
chromaDbPort=8000
chromaDbClltn01=sample_collection
embeddingModel01=text-embedding-ada-002
chromaQueryCnt01=1
llmModelLow=gpt-3.5-turbo
llmModelHigh=gpt-4-turbo
llmModelTemp=0.5
msgStoreConnectStr=sqlite:///C:\\aiTest\\chatSvrConfig\\chatHistSqlite.db

For Docker:
chromaDbPath=chatHistDB
chromaDbHost=host.docker.internal
msgStoreConnectStr=sqlite:///chatSvrConfig/chatHistSqlite.db


python virual environment:
bash
# Create a virtual environment (optional)
python -m venv gptSvrCrew-env
# Activate the environment (bash)
source 'gptSvrCrew-env\Scripts\activate'
deactivate


From the folder containing the app code, run the following docker commands: 
docker build -t comp-test-microsrv .
docker run -d --env-file C:\aiTest\chatSvrConfig\.env -p 8890:8890 -v C:\aiTest\chatSvrConfig\:/app/chatSvrConfig comp-test-microsrv



### For Linux Containers
From the folder containing the app code, run the following docker commands: 
docker build -t util-microsrvr .
docker run -d --env-file C:\aiTest\chatSvrConfig\.env -p 8890:8890 -v C:\aiTest\chatSvrConfig\:/app/chatSvrConfig --name util-microsrvr util-microsrvr

docker Linux images
docker tag util-microsrvr:latest lkdenherder/util-microsrvr:latest
docker push lkdenherder/util-microsrvr:latest

### For Windows Containers
docker build --platform windows/amd64 -t util-win-microsrvr .
docker run -d --env-file C:\aiTest\chatSvrConfig\.env -p 8890:8890 -v C:\aiTest\chatSvrConfig:c:\app\chatSvrConfig --name util-win-microsrvr util-win-microsrvr
docker run -d --env-file C:\aiTest\chatSvrConfigWin\.env -p 8890:8890 -v C:\aiTest\chatSvrConfigWin:c:\app\chatSvrConfig --name util-win-microsrvr util-win-microsrvr

docker Windows images
docker tag util-win-microsrvr:latest lkdenherder/util-win-microsrvr:latest
docker push lkdenherder/util-win-microsrvr:latest

