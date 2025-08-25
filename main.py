##### Collaborative AI Micro Service
## Author: Loren Den Herder
## Date: 8/19/2025
## Updated by: KC Fike - sampleChartDataHandler try block only
#####
### Setup libraries
import os
import tornado.ioloop
import tornado.web
import json
import requests
from dotenv import load_dotenv

### Connect ChromaDB with LangChain
# Load environment variables from .env file
load_dotenv()
imageWorkDir = os.getenv('imagePath')
docWorkDir = os.getenv('docPath')

### Get system prompts from json config file. 
fileName = 'prompts.json'
folderName = './chatSvrConfig'
file_path = os.path.join(folderName, fileName)
with open(file_path, 'r') as file:
    promptsData = json.load(file)

defaultChatSysPrompt = promptsData["defaultChatSysPrompt"]


### Setup LLM Request Handlers. 
## Configure request CORS headers.
class baseHandler(tornado.web.RequestHandler):
    def set_default_headers(self):
        self.set_header("Access-Control-Allow-Origin", "*") # Allows all access. May want to limit later.
        self.set_header("Access-Control-Allow-Headers", "x-requested-with, content-type") # Further access.
        self.set_header('Access-Control-Allow-Methods', 'POST, GET, OPTIONS')
    def options(self):
        self.set_status(204)
        self.finish()

class testHandler(baseHandler):
    async def get(self):
        self.write(json.dumps({"chatID": "DefaultTestChatID", "llmResponse":"It is working"}))


class sampleChartDataHandler(baseHandler):
    async def post(self):
        try:
            bodyData = json.loads(self.request.body)
            userChatID = bodyData.get('chatID')
            userSubject = bodyData.get('subject')
            userSystem = bodyData.get('systemPrompt')
            userPrompt = bodyData.get('prompt')
            chartType = bodyData.get('chartType', 'bar')

            # Call Northwind AI Backend API for query processing
            backend_url = os.getenv('BACKEND_API_URL', 'http://localhost:8000')
            
            api_response = requests.post(f"{backend_url}/query-with-viz", json={
                "question": userPrompt,
                "session_id": userChatID
            }, timeout=30)
            
            if api_response.status_code == 200:
                backend_data = api_response.json()
                
                # Format response for chart consumption 
                chart_response = {
                    "success": True,
                    "sql": backend_data.get("sql", ""),
                    "chartType": chartType,
                    "chatID": userChatID,
                    "subject": userSubject,
                    "data": backend_data.get("data", []),
                    "xKey": "name",
                    "yKey": "value",
                    "title": f"Chart: {userPrompt}"
                }
                
                # Format data for charts if we have results
                raw_data = backend_data.get("data", [])
                if raw_data and len(raw_data) > 0:
                    keys = list(raw_data[0].keys())
                    if len(keys) >= 2:
                        formatted_data = []
                        for row in raw_data:
                            name_val = str(row[keys[0]]) if row[keys[0]] else "Unknown"  
                            try:
                                value_val = float(row[keys[1]]) if row[keys[1]] else 0
                            except (ValueError, TypeError):
                                value_val = 0
                            formatted_data.append({"name": name_val, "value": value_val})
                        
                        chart_response.update({
                            "data": formatted_data,
                            "xLabel": keys[0],
                            "yLabel": keys[1],
                            "title": f"{keys[1]} by {keys[0]}"
                        })
                
                self.write(json.dumps(chart_response))
            else:
                # Backend API error
                self.set_status(500)
                self.write(json.dumps({
                    "success": False, 
                    "error": f"Backend API error: {api_response.status_code}"
                }))

        except json.JSONDecodeError:
            self.set_status(400) # Bad request
            self.write(json.dumps({"error": "Invalid JSON body"}))
        except Exception as e:
            self.set_status(500)
            self.write(json.dumps({"success": False, "error": str(e)}))


#class exampleMicroService(baseHandler):
#    async def post(self):
#        try:
#            bodyData = json.loads(self.request.body)
#            userChatID = bodyData.get('chatID')
#            userSubject = bodyData.get('subject')
#            userSystem = bodyData.get('systemPrompt')
#            userPrompt = bodyData.get('prompt')
#            
#            self.write("content from process")
#        except json.JSONDecodeError:
#            self.set_status(400) # Bad request
#            self.write("Invalid JSON body.")
#


def llmApp():
    return tornado.web.Application([
        (r"/", testHandler),
        (r"/samplechartdata", sampleChartDataHandler),
#        (r"/example", exampleMicroService),
    ],
    debug = True,
    autoreload = True)

if __name__ == "__main__":
    app = llmApp()
    port = 8893
    app.listen(port)
    print(f"Server is listening on localhost on port {port}")
    print("Updated sampleChartDataHandler with LLM SQL generation and sp_executesql")
    # To start the server on the current thread.
    tornado.ioloop.IOLoop.current().start()