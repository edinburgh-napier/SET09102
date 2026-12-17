---
title: Using an SSH tunnel
parent: Tools
grand_parent: Tutorials
has_children: false
has_toc: false
nav_order: 3
---

# Connecting to a shared database over an SSH tunnel

To connect a Java application to a database using an SSH tunnel, you'll need to establish an 
SSH connection to the server hosting the database, then configure your application to connect to the 
database through that tunnel.
    
![Fig. 1. What is an SSH tunnel?](images/ssh_tunnel.gif){: standalone #fig1 data-title="What is an SSH tunnel?" }

You would usually connect to a local database using a JDBC URL like the following:

``` text
jdbc:postgresql://IP_ADDRESS:5432/notesdb
```

The example assumes that we are using the default PostgreSQL port of 5432 and the IP address is included
so that we can access a database instance running inside a Docker container. The user name
(for example `notesapp`) and password are supplied separately from the URL, for example through your
application's configuration.

Once an SSH tunnel is set up, it effectively redirects traffic on the relevant port to the 
remote host. You may need to use the name of the remote database and the associated user 
credentials, but it will look a lot like a local connection as shown below. 

``` text
jdbc:postgresql://localhost:5432/REMOTE_DB_NAME
```

Use `REMOTE_USER_NAME` and `REMOTE_PASSWORD` as the credentials for this connection.

## Setup

1. Use a tool like PuTTY (on Windows) or the built-in SSH client on MacOS/Linux. 
2. Connect to the SSH server where the database resides.
3. Navigate to the "Connection" > "SSH" > "Tunnels" settings in your SSH client.
4. Enter the source port (e.g. 5432 for PostgreSQL) and the destination hostname and port 
   (e.g. localhost:5432, soc-app-liv-17.napier.ac.uk:5432). 
5. Click "Add" and then "Open" to establish the tunnel. 
6. Ensure the tunnel is working by attempting to connect to the database using a database client 
  (like DataGrip or DBeaver) through the tunnel's localhost address and port.
