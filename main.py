import FreeSimpleGUI as sg
from decompression import decompress_zip

# Row one
file_label = sg.Text('Select file to decompress:', size=(20, 1))
input1 = sg.Input(size=(40,1), key='file_input')
file_buton = sg.FileBrowse("Choose", key='file')

# Row two
folder_label = sg.Text('Select destination folder:', size=(20, 1))
input2 = sg.Input(size=(40,1), key='folder_input')
folder_buton = sg.FolderBrowse("Choose", key='folder')

# Row three
decompress_button = sg.Button('Decompress', key='decompress')
message = sg.Text(key='success', text_color='dark blue')

layout = [
    [file_label, input1, file_buton],
    [folder_label, input2, folder_buton],
    [decompress_button, message]
]

window = sg.Window('Decompress', layout=layout)

while True:
    event, values = window.read()
    print(event, values)
    match event:
        case "decompress":
            decompress_zip(values['file_input'], values['folder_input'])
            window["success"].update(value="Decompression successful!")
        case sg.WIN_CLOSED:
            break


window.close()