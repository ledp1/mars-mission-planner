import React, { useRef } from 'react';
import { useFrame } from '@react-three/fiber';

function Mars({ position }) {
  const meshRef = useRef();

  // Slow rotation
  useFrame((state, delta) => {
    if (meshRef.current) {
      meshRef.current.rotation.y += delta * 0.08;
    }
  });

  return (
    <group position={[position[0], position[1], position[2]]}>
      <mesh ref={meshRef}>
        <sphereGeometry args={[0.12, 32, 32]} />
        <meshStandardMaterial
          color="#ff6b6b"
          emissive="#7a1a1a"
          emissiveIntensity={0.2}
        />
      </mesh>
      {/* Orbit ring */}
      <mesh rotation={[Math.PI / 2, 0, 0]}>
        <ringGeometry args={[position[0] - 0.01, position[0] + 0.01, 64]} />
        <meshBasicMaterial color="#ff6b6b" opacity={0.3} transparent />
      </mesh>
    </group>
  );
}

export default Mars;
