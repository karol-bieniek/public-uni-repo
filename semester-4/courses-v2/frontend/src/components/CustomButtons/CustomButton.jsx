import styles from './CustomButton.module.css'


export default function CustomButton({ children, onClick, variant = 'primary', className = '', ...rest }) {
    return (
        <button
            className={`${styles.btn} ${styles[variant]} ${className}`}
            onClick={onClick}
            {...rest}
        >
            {children}
        </button>
    )
};