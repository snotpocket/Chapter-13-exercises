def replace_all(old, new, source_path, dest_path):
    # read the contents of the source file
    reader = open(source_path, 'r').readline().replace(old, new)
    open(dest_path, 'w').write(reader)
    # replace the old string with the new

    # write the result into the destination file
replace_all('hello world','python3.13','file/file.txt','file/file-new.txt')