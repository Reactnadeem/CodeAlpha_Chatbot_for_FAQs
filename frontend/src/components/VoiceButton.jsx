import { FaMicrophone } from 'react-icons/fa';

function VoiceButton({ onClick }) {
  return (
    <button className="voice-btn" onClick={onClick}>
      <FaMicrophone />
    </button>
  );
}

export default VoiceButton;
