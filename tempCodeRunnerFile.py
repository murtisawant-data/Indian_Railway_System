class FileReader:
    @staticmethod
    def read_file(filename):
        try:
            with open(filename,"r") as file:
                return file.read()
        except FileNotFoundError:
            return "file note fount. please check the file path."

        print(FileReader.read_file("sample.txt"))