##### Collaborative AI Micro Service
## Author: Loren Den Herder
## Date: 8/19/2025
#####
### Setup libraries
import os
import tornado.ioloop
import tornado.web
import json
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
            
            sampleData = """Any Markdown content.  Probably a view of the data here

```chartdata_bar
{
  "data": [
    { "name": "A", "value": 12 },
    { "name": "B", "value": 19 }
  ],
  "xKey": "name",
  "yKey": "value",
  "title": "Sample Bar Chart"
}
```
Any Markdown content. Probably an AI explanation of the data results here.

"""
            self.write(sampleData)
        except json.JSONDecodeError:
            self.set_status(400) # Bad request
            self.write("Invalid JSON body.")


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
    # To start the server on the current thread.
    tornado.ioloop.IOLoop.current().start()
