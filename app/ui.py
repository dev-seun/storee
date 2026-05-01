

import gradio as gr
from .agent import chat, handle_message

 
with gr.Blocks(
    theme=gr.themes.Soft(), # type: ignore
    title="Medrien Store Agent"
) as demo:

    # Header
    gr.Markdown("""
    # 🛒 Medrien Store Agent  
    ### Real-time sales and product support powered by MCP + LangGraph
    """)

    # Chat display
    chatbot = gr.Chatbot(height=500)

    # Input row
    with gr.Row():
        textbox = gr.Textbox(
            placeholder="Ask about products, orders, or sales support...",
            scale=6
        )
        send_btn = gr.Button("Send 🚀", variant="primary", scale=1)
 
    textbox.submit(
        fn=handle_message,
        inputs=[textbox, chatbot],
        outputs=[textbox, chatbot]
    )

    send_btn.click(
        fn=handle_message,
        inputs=[textbox, chatbot],
        outputs=[textbox, chatbot]
    )
 
    gr.Markdown("### 💬 Try one of these:")

    with gr.Row():
        for prompt in [
            "Show me all available products",
            "What is the price of SKU 0001?",
            "I want to place an order",
            "Check my order status",
            "Do you have laptops in stock?"
        ]:
            btn = gr.Button(prompt, variant="huggingface", size="md")
            btn.click(
                fn=handle_message,
                inputs=[gr.State(prompt), chatbot],
                outputs=[textbox, chatbot]
            )

    # Footer
    gr.Markdown("""
    ---
    ⚡ Powered by MCP Tools • LangGraph Agent • OpenRouter
    """)
 
