import React, { useRef } from 'react';
import { useFrame } from '@react-three/fiber';
import { Text } from '@react-three/drei';

function Earth({ position }) {
  const meshRef = useRef();

  // Slow rotation
  useFrame((state, delta) => {
    if (meshRef.current) {
      meshRef.current.rotation.y += delta * 0.1;
    }
  });

  return (
    <group position={[position[0], position[1], position[2]]}>
      <mesh ref={meshRef}>
        <sphereGeometry args={[0.15, 32, 32]} />
        <meshStandardMaterial
          color="#4a9eff"
          emissive="#1a4a7a"
          emissiveIntensity={0.2}
        />
      </mesh>
      {/* Orbit ring */}
      <mesh rotation={[Math.PI / 2, 0, 0]}>
        <ringGeometry args={[position[0] - 0.01, position[0] + 0.01, 64]} />
        <meshBasicMaterial color="#4a9eff" opacity={0.3} transparent />
      </mesh>
    </group>
  );
}

export default Earth;
