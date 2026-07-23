export async function streamPost(url, body, onMessage, onDone, onError) {
  try {
    const response = await fetch(url, {
      method: "POST",
      headers: {
        "Content-Type": "application/json",
      },
      body: JSON.stringify(body),
    });

    if (!response.body) throw new Error("No stream");

    const reader = response.body.getReader();
    const decoder = new TextDecoder("utf-8");

    let buffer = "";

    while (true) {
      const { done, value } = await reader.read();
      if (done) break;

      buffer += decoder.decode(value, { stream: true });

      const parts = buffer.split("\n\n");
      buffer = parts.pop();

      for (let part of parts) {
        if (part.startsWith("data: ")) {
          const text = part.replace("data: ", "");

          if (text.trim() === "[DONE]") {
            onDone?.();
            return;
          }

          onMessage(text);
        }
      }
    }

    onDone?.();
  } catch (err) {
    onError?.(err);
  }
}
