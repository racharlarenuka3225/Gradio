import gradio as gr

def greet(name, intensity):
    return "Hello " + name + "❤️" * int(intensity)

demo = gr.Interface(
    fn=greet,
    inputs=[gr.Textbox(label="Your Name"), gr.Slider(1, 10, step=1, label="Intensity")],
    outputs="text"
)

# Add share=True to get a public link
demo.launch(share=True)
