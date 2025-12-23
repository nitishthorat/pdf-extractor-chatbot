# Nexus - AI Chatbot for PDF Q&A

Nexus is an intelligent chatbot application that allows you to upload PDF documents and ask questions about their content. Built with Streamlit and powered by OpenAI's language models, it uses advanced natural language processing to provide accurate answers based on your documents.

## Features

- 📄 **PDF Document Upload**: Upload PDF files directly through the web interface
- 🔍 **Intelligent Text Extraction**: Automatically extracts and processes text from PDF documents
- 🧠 **Smart Chunking**: Breaks down documents into manageable chunks for efficient processing
- 🔎 **Semantic Search**: Uses FAISS vector store for fast and accurate document similarity search
- 💬 **Question Answering**: Ask questions about your documents and get contextual answers
- 🎨 **User-Friendly Interface**: Clean and intuitive Streamlit-based web interface

## Prerequisites

- Python 3.8 or higher
- OpenAI API key ([Get one here](https://platform.openai.com/api-keys))

## Installation

1. **Clone the repository**

   ```bash
   git clone <repository-url>
   cd ai-chatbot
   ```

2. **Create a virtual environment**

   ```bash
   python3 -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**

   ```bash
   pip install -r requirements.txt
   ```

4. **Set up environment variables**

   Create a `.env` file in the project root:

   ```bash
   touch .env
   ```

   Add your OpenAI API key to the `.env` file:

   ```
   OPENAI_API_KEY=your_api_key_here
   ```

## Usage

1. **Start the Streamlit application**

   ```bash
   streamlit run chatbot.py
   ```

2. **Open your browser**

   The application will automatically open in your default browser at `http://localhost:8501`

3. **Upload a PDF**

   - Click on "Upload a PDF file and start asking questions" in the sidebar
   - Select a PDF file from your computer

4. **Ask questions**

   - Once the PDF is processed, type your question in the text input field
   - Press Enter or click outside the input to get your answer

## How It Works

1. **Document Processing**: When you upload a PDF, the application:

   - Extracts text from all pages
   - Splits the text into chunks of 1000 characters with 200 character overlap
   - Generates embeddings using OpenAI's embedding model
   - Stores embeddings in a FAISS vector store

2. **Question Answering**: When you ask a question:
   - The system searches for the most relevant document chunks using semantic similarity
   - Retrieves the top 3 most relevant chunks
   - Uses OpenAI's GPT-3.5-turbo model to generate an answer based on the retrieved context

## Project Structure

```
ai-chatbot/
├── chatbot.py          # Main application file
├── requirements.txt    # Python dependencies
├── .gitignore         # Git ignore rules
├── .env               # Environment variables (not committed)
└── README.md          # This file
```

## Technologies Used

- **Streamlit**: Web application framework
- **LangChain**: LLM application framework
- **OpenAI**: Embeddings and chat models
- **FAISS**: Vector similarity search
- **PyPDF2**: PDF text extraction
- **python-dotenv**: Environment variable management

## Configuration

You can modify the following parameters in `chatbot.py`:

- **Chunk size**: Default is 1000 characters (line 36)
- **Chunk overlap**: Default is 200 characters (line 37)
- **Number of retrieved chunks**: Default is 3 (line 53)
- **LLM model**: Default is "gpt-3.5-turbo" (line 58)
- **Temperature**: Default is 0 for deterministic answers (line 59)
- **Max tokens**: Default is 1000 (line 60)

## Troubleshooting

### ModuleNotFoundError

If you encounter import errors, make sure you've activated your virtual environment and installed all dependencies:

```bash
source venv/bin/activate
pip install -r requirements.txt
```

### API Key Issues

Ensure your `.env` file exists and contains a valid OpenAI API key:

```
OPENAI_API_KEY=sk-...
```

### PDF Processing Errors

- Make sure the PDF is not password-protected
- Ensure the PDF contains extractable text (not just images)
- Try with a different PDF file

## Limitations

- Currently supports only PDF files
- Processing time depends on PDF size
- Requires an active internet connection for OpenAI API calls
- Vector store is stored in memory (resets on app restart)

## Future Enhancements

- [ ] Support for multiple file formats (DOCX, TXT, etc.)
- [ ] Persistent vector store storage
- [ ] Chat history and conversation context
- [ ] Multiple document support
- [ ] Export conversation history
- [ ] Custom model selection

## License

This project is open source and available under the MIT License.

## Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## Support

For issues, questions, or suggestions, please open an issue on the repository.

---

Made with ❤️ using Streamlit and OpenAI
