import { type ComponentProps } from "react"
import { twMerge } from "tailwind-merge"


type Variant = "primary" | "secondary" | "ghost-destructive"

type ButtonProps = {
    variant? : "primary" | "secondary" | "ghost-destructive"
    loading?: boolean
} & ComponentProps<"button">

export function Button({variant = "primary", loading=false, className, children, disabled, ...props}: ButtonProps) {
    return <button
        {...props}
        disabled={disabled || loading}
        aria-busy={loading}
        className={
            twMerge(
                "inline-flex items-center justify-center gap-2 transition-colors rounded px-2 py-1 disabled:opacity-30 disabled:cursor-not-allowed",
                getVariantStyles(variant),
                loading && "disabled:opacity-70 disabled:cursor-wait",
                className
            )
        }
    >
        {loading && (
            <span className="size-4 rounded-full border-2 border-current border-t-transparent animate-spin"/>
        )}
        {children}
    </button>

}

function getVariantStyles(variant: Variant) {
    switch(variant) {
        case "primary":
            return "text-zinc-900 bg-amber-300 hover:bg-amber-200"
        case "secondary":
            return "bg-zinc-700 hover:bg-zinc-600 text-zinc-400"
        case "ghost-destructive":
            return "hover:bg-red-800 text-red-800 hover:text-red-200"
        default:
            throw new Error(`Invalid variant ${variant satisfies never}`)
    }
}