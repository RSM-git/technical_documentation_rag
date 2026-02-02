import gradio as gr

from rag.pipeline import rag_answer

def ask(question):
    answer, sources = rag_answer(question)
    return answer, "\n".join(sources)


with gr.Blocks() as demo:
    gr.Markdown("# Technical Documentation RAG Assistant")

    question = gr.Textbox(label="Ask a question")
    answer = gr.Textbox(label="Answer")
    sources = gr.Textbox(label="Sources")


    ask_button = gr.Button("Ask")
    ask_button.click(ask, inputs=question, outputs=[answer, sources])


demo.launch()
