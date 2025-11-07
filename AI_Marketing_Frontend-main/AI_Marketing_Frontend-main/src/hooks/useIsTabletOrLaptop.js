// hooks/useIsTabletOrLaptop.js
import { useEffect, useState } from 'react';

export default function useIsTabletOrLaptop() {
  const [isTabletOrLaptop, setIsTabletOrLaptop] = useState(false);

  useEffect(() => {
    const mediaQuery = window.matchMedia('(min-width: 768px)'); // Tablet and up

    const handleChange = (e) => setIsTabletOrLaptop(e.matches);

    mediaQuery.addListener(handleChange);
    handleChange(mediaQuery); // Initial check

    return () => mediaQuery.removeListener(handleChange);
  }, []);

  return isTabletOrLaptop;
}
