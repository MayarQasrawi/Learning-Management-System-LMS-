

# def validate_video_file(file):
#     valid_extensions = ['.mp4', '.avi', '.mov', '.wmv']
#     ext = os.path.splitext(file.name)[1].lower()
#     if ext not in valid_extensions:
#         raise ValidationError('Invalid video format')
#     if file.size > 100 * 1024 * 1024:  # 100MB limit
#         raise ValidationError('Video file too large')

# def validate_document_file(file):
#     valid_extensions = ['.pdf', '.doc', '.docx', '.txt']
#     ext = os.path.splitext(file.name)[1].lower()
#     if ext not in valid_extensions:
#         raise ValidationError('Invalid document format')
#     if file.size > 10 * 1024 * 1024:  # 10MB limit
#         raise ValidationError('Document file too large')
