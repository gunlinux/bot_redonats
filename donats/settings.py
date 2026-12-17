import os
from dotenv import load_dotenv

load_dotenv()


# NATS JetStream
nats_url: str = os.environ.get('NATS_URL', 'nats://app:password@localhost:4222')

# Beer consumer
BEER_URL: str = os.environ.get('BEER_URL', 'http://127.0.0.1:6016/donate')

# Retwitch
RECLIENT_ID: str = os.environ.get('RECLIENT_ID', '')
RECLIENT_SECRET: str = os.environ.get('RECLIENT_SECRET', '')
REOWNER_ID: str = os.environ.get('REOWNER_ID', '')
REBOT_ID: str = os.environ.get('REBOT_ID', '')
TOKEN_FILE: str = os.environ.get('TOKEN_FILE', 'tokens.json')
CHANNEL_TOKEN_FILE: str = os.environ.get('CHANNEL_TOKEN_FILE', 'channels_tokens.json')

# paths
COMMAND_DIR: str = os.environ.get('COMMAND_DIR', './commands/')
scripts_path: str = 'local_events/scripts/'


# NATS streams, subjects and consumers
DONATIONS_STREAM = 'DONATIONS'
DONATIONS_SUBJECT = 'donations.events'
DONATIONS_CONSUMER = 'donats-worker'
TWITCH_OUT_STREAM = 'TWITCH_OUT'
TWITCH_OUT_SUBJECT = 'twitch.out'
