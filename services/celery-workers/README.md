# MusicVerse Celery Workers

This service contains the Celery workers responsible for all asynchronous background processing. Key responsibilities include:
- Interacting with external AI APIs (Suno, Google Lyria, etc.).
- Processing and transcoding audio files.
- Updating the database with the results of long-running tasks.
