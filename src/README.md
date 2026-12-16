## read_once.py

It acts as a Client: it opens the **TCP connection**, sends a request saying "read **12 holding registers** from **address 0** on **device 1**" and waits for the response.

________________________________________________________________________________________________________________________________________

>[!NOTE]
>`WinError 10061` means that the host is inactive or rejected the connection at this IP or in the specific PORT.
>That Error occurred when I try running the system without the simulator running.

