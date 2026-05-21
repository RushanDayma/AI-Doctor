import os
import gradio as gr

# Importing custom modules
from Brain_of_the_Doctor import encode_image, analyse_image_with_query
from voice_of_the_doctor import text_to_speech_with_gtts
from voice_of_the_patient import record_audio, transcribe_with_groq


system_prompt="""You have to act as a professional doctor, i know you are not but this is for learning purpose. 
            What's in this image?. Do you find anything wrong with it medically? 
            If you make a differential, suggest some remedies for them. Donot add any numbers or special characters in 
            your response. Your response should be in one long paragraph. Also always answer as if you are answering to a real person.
            Donot say 'In the image I see' but say 'With what I see, I think you have ....'
            Dont respond as an AI model in markdown, your answer should mimic that of an actual doctor not an AI bot, 
            Keep your answer concise (max 2 sentences). No preamble, start your answer right away please"""


def process_inputs(audio_filepath, image_filepath):
    # RECTIFIED: Matching the positional argument order of your definition -> (stt_model, audio_filepath, GROQ_API_KEY)
    speech_to_text_output = transcribe_with_groq(
        "whisper-large-v3-turbo", 
        audio_filepath, 
        os.environ.get("GROQ_API_KEY")
    )

    # Handle the image input
    if image_filepath:
        # Combining system prompt guidelines with user audio transcription context
        combined_query = system_prompt + "\nPatient Question: " + speech_to_text_output
        doctor_response_object= analyse_image_with_query(
            model="meta-llama/llama-4-scout-17b-16e-instruct", 
            query=combined_query, 
            encoded_image=encode_image(image_filepath)
        ) 
        doctor_response = doctor_response_object.content
    else:
        doctor_response = "No image provided for me to analyze. Please provide a diagnostic image."

    # Define the output destination explicitly
    output_audio_path = "final.mp3"
    
    # Generate the audio file
    text_to_speech_with_gtts(input_text=doctor_response, output_filepath=output_audio_path) 

    # RECTIFIED: Return the string path to the file so Gradio's UI can play it!
    return speech_to_text_output, doctor_response, output_audio_path


# Create the interface
iface = gr.Interface(
    fn=process_inputs,
    inputs=[
        gr.Audio(sources=["microphone"], type="filepath"),
        gr.Image(type="filepath")
    ],
    outputs=[
        gr.Textbox(label="Speech to Text (Patient)"),
        gr.Textbox(label="Doctor's Response"),
        # RECTIFIED: Left blank so it dynamically displays the returned output_audio_path
        gr.Audio(label="Doctor's Voice Response")
    ],
    title="AI Doctor with Vision and Voice"
)

# Launch the application
if __name__ == "__main__":
    iface.launch(debug=True)