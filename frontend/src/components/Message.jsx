function Message({ sender, text, confidence }) {
  return (
    <div className={`message ${sender}`}>
      <p>{text}</p>

      {confidence !== undefined && (
        <span className="confidence">
          Match: {(confidence * 100).toFixed(0)}%
        </span>
      )}
    </div>
  );
}

export default Message;
