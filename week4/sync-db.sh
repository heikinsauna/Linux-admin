#!/bin/bash

DBNAME="webstats"
TARGET="ubuntu@192.168.1.174"

sudo -u postgres pg_dump -c $DBNAME | \
ssh -i /root/.ssh/sync_ed25519 $TARGET \
"sudo -u postgres psql $DBNAME"